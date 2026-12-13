![PyKit banner](https://x.com/yaroo_dev/status/2132040556188430781/photo/1)

# PyKit

PyKit is a command-line toolkit for hashing files and checking their checksums. It includes both an interactive menu and direct commands.

## Architecture

The diagram below shows how the CLI, interactive interface, and security modules are organized:

![PyKit architecture](pykit_archi.png)

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/)

## Install

Clone the repository and sync its dependencies:

```bash
git clone https://github.com/webwithyaroo/Python-Security-Toolkit.git
cd Python-Security-Toolkit
uv sync
```

Run PyKit from the project directory with `uv run`.

## Usage

### Interactive menu

Run PyKit without a subcommand to open the interactive menu:

```bash
uv run pykit
```

Use the menu to hash a file or verify a file against an expected checksum.

### Hash a file

Hash a file with the default SHA-256 algorithm:

```bash
uv run pykit hash ./path/to/file
```

Choose another algorithm with `--algorithm` or `-a`:

```bash
uv run pykit hash ./path/to/file --algorithm sha512
uv run pykit hash ./path/to/file -a blake2b
```

The CLI documents SHA-256, SHA-512, BLAKE2b, and MD5 as algorithm choices.

### Verify a checksum

Add `--check` (or `-c`) to hash the file and enter the expected checksum when prompted:

```bash
uv run pykit hash ./path/to/file --check
```

The default algorithm is SHA-256. Select a different algorithm if the expected checksum was generated with one:

```bash
uv run pykit hash ./path/to/file --check --algorithm blake2b
```

PyKit reports whether the calculated and expected checksums match. A checksum comparison is only meaningful when the expected checksum comes from a source you trust.

> **Note:** MD5 is provided for compatibility, not for security-sensitive uses. Prefer SHA-256 or another modern hash algorithm when choosing a new checksum format.

### Help

Show available commands and options:

```bash
uv run pykit --help
uv run pykit hash --help
```

## Development

Install the project and its development dependencies:

```bash
uv sync
```

Run the test suite and linter:

```bash
uv run pytest
uv run ruff check .
```
