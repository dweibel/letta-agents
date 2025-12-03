# UV Setup Guide

This project uses [UV](https://github.com/astral-sh/uv), a fast Python package manager written in Rust.

## Installation

### On macOS/Linux
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### On Windows
```bash
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Or with brew/apt/etc.
```bash
# macOS
brew install uv

# Debian/Ubuntu
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or check https://github.com/astral-sh/uv#installation
```

## Quick Start

### Sync dependencies
```bash
# Install project dependencies
uv sync

# With development dependencies (linting, testing, etc.)
uv sync --all-extras
```

### Run scripts
```bash
# Run any Python script in the project environment
uv run python scripts/list_agents.py
uv run python examples/simple_chat.py
```

### Run in REPL
```bash
# Start Python REPL with project environment
uv run python
```

## Common UV Commands

```bash
# Install all dependencies
uv sync

# Install specific group
uv sync --only dev

# Add a new package
uv add requests

# Add dev dependency
uv add --dev pytest

# Update packages
uv lock --upgrade

# Run a command in the environment
uv run python script.py

# Run command with extras
uv run --all-extras python script.py
```

## Project Configuration

Dependencies are defined in `pyproject.toml`:

- **Main dependencies**: `letta-client`, `python-dotenv`, `pydantic`, `pyyaml`, `requests`
- **Dev dependencies** (optional): `pylint`, `black`, `pytest`, `pytest-cov`

## Lock File

The `uv.lock` file pins exact versions for reproducible installs. Commit this to version control.

```bash
# Update lock file
uv lock

# Update specific package
uv lock --upgrade-package letta-client
```

## Virtual Environment

UV automatically creates and manages a virtual environment in `.venv/`. You can also:

```bash
# Use explicit venv path
uv venv /path/to/venv

# Activate (if needed)
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate      # Windows
```

## Comparison to pip

| Task | pip | uv |
|------|-----|-----|
| Install deps | `pip install -r requirements.txt` | `uv sync` |
| Add package | `pip install package` | `uv add package` |
| Run script | `python script.py` | `uv run python script.py` |
| Speed | Slow | **Very fast** |
| Lock file | `pip freeze > requirements.txt` | `uv.lock` (auto-generated) |

## Benefits of UV

- ⚡ **10-100x faster** than pip
- 🔒 **Deterministic** installs with lock file
- 📦 **Drop-in replacement** for pip
- 🚀 **Single binary** - no dependencies
- 🔍 **Better error messages** and resolution
