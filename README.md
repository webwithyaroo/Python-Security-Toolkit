For a CLI tool, users want to know what it does, how to install it, and how to run it within seconds. Copy this structure into your README.md:

# my-cli

A concise one-sentence description of what your CLI tool solves.

## Features
* Fast command-line execution with built-in `--help` support
* Key feature 2
* Key feature 3

## Installation

Install globally using `pipx` (recommended for CLI tools):
```bash
pipx install .
```

Or install in a local virtual environment for development:
```bash
git clone https://github.com
cd my-cli
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## Usage

### Basic Example
```bash
mycli greet Ada
# Output: Hello, Ada!
```

### Options & Flags
```bash
mycli greet Ada --loud
# Output: HELLO, ADA!
```

Run `mycli --help` or `mycli <command> --help` to see all available commands and flags.

## Development & Testing

Run the test suite and linter:
```bash
pytest
ruff check .
```

## License
MIT
