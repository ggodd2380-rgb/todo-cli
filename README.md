# todo-cli

A small command-line todo manager in Python, with JSON persistence.

## Usage

```bash
python3 cli.py add "buy milk"
python3 cli.py list --filter open
python3 cli.py done 1
python3 cli.py remove 1
```

`--file` selects the JSON store (default `tasks.json`).

Unknown ids print a message to stderr and exit 1.

## Layout

| File | Purpose |
|---|---|
| `models.py` | `Task` dataclass |
| `storage.py` | JSON load/save, monotonic id counter |
| `core.py` | add / list / complete / remove |
| `cli.py` | argparse entry point |
| `tests/` | pytest suite (18 tests) |

## Tests

```bash
python3 -m pytest -q
```
