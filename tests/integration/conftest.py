"""Integration test fixtures for talking to a local Letta server.

These fixtures create test-scoped agents and ensure the Letta server
is left in the same state it was in before the test session began.

Guidelines enforced by these helpers:
- Any created artifact is prefixed with `test`.
- At session teardown, agents created during the tests whose id/name
  start with `test` (or that weren't present before the tests) are deleted.

Note: These fixtures use the `letta-client` SDK if available. Ensure
`LETTA_SERVER_URL` (or `LETTA_BASE_URL`) and optional `LETTA_API_KEY`
are set in the environment when running integration tests.
"""
from __future__ import annotations

import os
import uuid
import time
from typing import Callable

import pytest

try:
    from letta_client import Letta
except Exception:  # pragma: no cover - SDK import failure only in environments missing deps
    Letta = None


def _base_url() -> str:
    return os.getenv("LETTA_SERVER_URL") or os.getenv("LETTA_BASE_URL") or "http://localhost:8283"


@pytest.fixture(scope="session")
def letta_client():
    """Return an instantiated Letta client.

    Uses environment variables to locate the local server. If the
    Python SDK isn't installed this fixture will raise so the test
    author knows to install dependencies.
    """
    if Letta is None:
        raise RuntimeError("letta-client SDK is not installed in this environment")

    base = _base_url()
    api_key = os.getenv("LETTA_API_KEY")
    kwargs = {"base_url": base}
    if api_key:
        kwargs["api_key"] = api_key

    client = Letta(**kwargs)
    return client


@pytest.fixture(scope="session", autouse=True)
def server_state_snapshot(letta_client):
    """Capture server agent list before tests and clean up test artifacts after.

    This fixture runs automatically for the session and enforces the rule
    that test-created agents are deleted at the end of the run. It relies
    on the convention that tests prefix any created names/IDs with `test`.
    """
    # Snapshot agents
    try:
        existing_agents = letta_client.agents.list()
    except Exception:
        existing_agents = []

    existing_ids = set()
    for a in existing_agents:
        aid = getattr(a, "id", None) or (a.get("id") if isinstance(a, dict) else None)
        if aid:
            existing_ids.add(aid)

    # Snapshot tools and sources if supported by the SDK
    def _snapshot_collection(client, attr: str):
        out = set()
        col = getattr(client, attr, None)
        if not col:
            return out
        list_fn = getattr(col, "list", None)
        try:
            items = list_fn() if callable(list_fn) else []
        except Exception:
            items = []

        for it in items:
            iid = getattr(it, "id", None) or (it.get("id") if isinstance(it, dict) else None)
            if iid:
                out.add(iid)
        return out

    existing_tool_ids = _snapshot_collection(letta_client, "tools")
    existing_source_ids = _snapshot_collection(letta_client, "sources")

    # Snapshot other candidate collections that the SDK exposes and that
    # tests may create artifacts in (blocks, folders, archives, etc.). We
    # only snapshot collections that actually exist on the client.
    candidate_collections = [
        "blocks",
        "folders",
        "archives",
        "batches",
        "templates",
        "tags",
        "passages",
        "runs",
        "steps",
    ]

    existing_collections = {}
    for col in candidate_collections:
        existing_collections[col] = _snapshot_collection(letta_client, col)

    yield

    # Teardown: remove agents created by tests (safest if prefixed with 'test')
    try:
        current_agents = letta_client.agents.list()
    except Exception:
        current_agents = []

    for a in current_agents:
        aid = getattr(a, "id", None) or (a.get("id") if isinstance(a, dict) else None)
        name = getattr(a, "name", None) or (a.get("name") if isinstance(a, dict) else "")
        if not aid:
            continue

        # If agent existed before tests, skip it
        if aid in existing_ids:
            continue

        # If agent name or id starts with 'test', delete it
        if str(aid).startswith("test") or (isinstance(name, str) and name.startswith("test")):
            try:
                letta_client.agents.delete(aid)
            except Exception:
                # Best-effort: try again after a short pause
                time.sleep(0.5)
                try:
                    letta_client.agents.delete(aid)
                except Exception:
                    # Give up silently; don't raise during teardown
                    pass

    # Cleanup test-created tools and sources (best-effort)
    def _cleanup_collection(client, attr: str, existing_ids: set):
        col = getattr(client, attr, None)
        if not col:
            return

        list_fn = getattr(col, "list", None)
        if not callable(list_fn):
            return

        try:
            items = list_fn()
        except Exception:
            return

        for it in items:
            iid = getattr(it, "id", None) or (it.get("id") if isinstance(it, dict) else None)
            name = getattr(it, "name", None) or (it.get("name") if isinstance(it, dict) else "")
            if not iid:
                continue

            if iid in existing_ids:
                continue

            if str(iid).startswith("test") or (isinstance(name, str) and name.startswith("test")):
                # Try common delete method names safely
                for delete_fn_name in ("delete", "remove", "delete_tool", "delete_from_id"):
                    delete_fn = getattr(col, delete_fn_name, None)
                    if callable(delete_fn):
                        try:
                            delete_fn(iid)
                            break
                        except Exception:
                            time.sleep(0.25)
                            try:
                                delete_fn(iid)
                                break
                            except Exception:
                                continue

    # Tools require a slightly different delete path in the SDK; implement
    # a dedicated handler that calls the tools resource delete method
    # directly and falls back to the generic collection cleanup on failure.
    def _cleanup_tools(client, existing_ids: set):
        tools_res = getattr(client, "tools", None)
        if not tools_res:
            return

        # Gather current tools
        try:
            items = tools_res.list()
        except Exception:
            items = []

        for it in items:
            iid = getattr(it, "id", None) or (it.get("id") if isinstance(it, dict) else None)
            name = getattr(it, "name", None) or (it.get("name") if isinstance(it, dict) else "")
            if not iid:
                continue

            if iid in existing_ids:
                continue

            if str(iid).startswith("test") or (isinstance(name, str) and name.startswith("test")):
                # Prefer the SDK's tools.delete(id) method
                delete_fn = getattr(tools_res, "delete", None)
                if callable(delete_fn):
                    try:
                        delete_fn(iid)
                        continue
                    except Exception:
                        # best-effort: fall through to alternate delete attempts
                        pass

                # Try alternate delete method names on the tools resource
                for alt in ("remove", "delete_tool", "delete_from_id"):
                    fn = getattr(tools_res, alt, None)
                    if callable(fn):
                        try:
                            fn(iid)
                            break
                        except Exception:
                            time.sleep(0.25)
                            try:
                                fn(iid)
                                break
                            except Exception:
                                continue

        # Also attempt to run the generic cleanup if something remains
        _cleanup_collection(client, "tools", existing_ids)

    _cleanup_tools(letta_client, existing_tool_ids)
    _cleanup_collection(letta_client, "sources", existing_source_ids)

    # Cleanup additional collections
    for col_name, ids in existing_collections.items():
        _cleanup_collection(letta_client, col_name, ids)


@pytest.fixture
def test_agent_factory(letta_client) -> Callable[[str, dict], object]:
    """Factory that creates test-prefixed agents and returns the created agent object.

    Usage:
        agent = test_agent_factory(name_suffix="my-feature")

    The returned object is the raw agent return value from the SDK.
    """

    def _create(name_suffix: str | None = None, memory_blocks: list | None = None, **kwargs):
        name_suffix = name_suffix or str(uuid.uuid4())[:8]
        agent_name = f"test-agent-{name_suffix}"

        mb = memory_blocks or [
            {"label": "human", "value": "Test user."},
            {"label": "persona", "value": "Test persona."},
        ]

        payload = {
            "memory_blocks": mb,
            "tools": [],
            "model": kwargs.pop("model", "openai/gpt-4o-mini"),
            "embedding": kwargs.pop("embedding", "openai/text-embedding-3-small"),
        }
        # Allow passing through extra create kwargs
        payload.update(kwargs)

        agent = letta_client.agents.create(**{"memory_blocks": payload["memory_blocks"], "tools": payload["tools"], "model": payload["model"], "embedding": payload["embedding"], "name": agent_name})

        # Try to normalize the returned agent object to include an `id` and `name`.
        aid = getattr(agent, "id", None) or (agent.get("id") if isinstance(agent, dict) else None) or getattr(agent, "agent_id", None) or (agent.get("agent_id") if isinstance(agent, dict) else None)
        aname = getattr(agent, "name", None) or (agent.get("name") if isinstance(agent, dict) else None)

        if not aid:
            # SDK didn't return an id: fall back to listing agents and finding by name
            try:
                all_agents = letta_client.agents.list()
            except Exception:
                all_agents = []

            for a in all_agents:
                cand_name = getattr(a, "name", None) or (a.get("name") if isinstance(a, dict) else None)
                cand_id = getattr(a, "id", None) or (a.get("id") if isinstance(a, dict) else None) or getattr(a, "agent_id", None) or (a.get("agent_id") if isinstance(a, dict) else None)
                if cand_name == agent_name or (isinstance(cand_name, str) and cand_name.startswith("test-agent-")):
                    agent = a
                    aid = cand_id
                    aname = cand_name
                    break

        # If we still don't have an id, raise so tests fail early with useful info.
        if not (aid or aname):
            raise RuntimeError(f"Could not determine created agent id/name from SDK response: {agent}")

        # Normalize to a dict-like object for downstream tests
        try:
            # If SDK object has attributes, build a dict
            norm = {"id": aid, "name": aname}
        except Exception:
            norm = agent

        return norm

    return _create
