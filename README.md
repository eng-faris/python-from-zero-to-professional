# Python from Zero to Professional: companion code

This repository holds the code that goes with the book *Python from Zero to Professional: Build a Real Project with uv, pytest, and Types*.

- The project in the root is Ledger, a small expense tracker. Its history has one commit per stage, and tags such as `ch21` mark the state at the end of a chapter. Tags exist only for the stages that changed the project.
- The folder `examples/` holds the small standalone scripts of each chapter, in folders named `ch03`, `ch04`, and so on.

## Requirements

- Python 3.15 and [uv](https://docs.astral.sh/uv/). The code was run on macOS with uv 0.14.0 and Python 3.15.3.

## Run it

```
uv sync
uv run pytest -q
uv run ledger --help
```

## Notes

- Tokens and passwords in the code are made-up demonstration values.
- The code was run on macOS only. Other systems may behave differently.
