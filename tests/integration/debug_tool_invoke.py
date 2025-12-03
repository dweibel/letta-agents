"""Debug helper: create a test tool and agent, invoke tool, print raw messages.

Run with:
    python tests/integration/debug_tool_invoke.py
"""
from letta_client import Letta
from tools.tool_registry import ToolRegistry
import os
import json


def test_invokable_tool_debug(query: str) -> str:
    """Echo tool used for invocation debug.

    Args:
        query: the text to echo

    Returns:
        echoed text
    """
    return f"invoked:{query}"


def main():
    c = Letta(base_url=os.getenv('LETTA_SERVER_URL', 'http://localhost:8283'), api_key=os.getenv('LETTA_API_KEY'))
    reg = ToolRegistry()

    print('Creating tool...')
    tool = reg.create_tool_in_letta(test_invokable_tool_debug)
    print('Tool created:', tool)

    print('Creating agent...')
    agent = c.agents.create(
        name='test-agent-debug-toolcall',
        memory_blocks=[{'label': 'human', 'value': 'debug'}, {'label': 'persona', 'value': 'debug'}],
        tool_ids=[tool['id']],
        model='openai/gpt-4o-mini',
        embedding='openai/text-embedding-3-small',
    )
    aid = getattr(agent, 'id', None) or (agent.get('id') if isinstance(agent, dict) else None)
    print('Agent id:', aid)

    print('Invoking tool via agent...')
    kwargs_str = json.dumps({'query': 'hello-tool'})
    resp = c.agents.messages.create(aid, messages=[{'role': 'user', 'content': 'Invoke tool for debug'}], assistant_message_tool_name=tool['name'], assistant_message_tool_kwarg=kwargs_str)

    print('Response repr:', repr(resp))
    msgs = getattr(resp, 'messages', None) or (resp.get('messages') if isinstance(resp, dict) else [])
    print('Messages count:', len(msgs))
    for idx, m in enumerate(msgs):
        print('--- MESSAGE', idx, '---')
        # print as dict if possible
        try:
            d = m.__dict__
        except Exception:
            d = m
        print(d)


if __name__ == '__main__':
    main()
