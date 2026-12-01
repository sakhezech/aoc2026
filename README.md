# Advent of Code 2026

Advent of Code 2026 solutions.

## Design

General:

- Standard libraries only, no external or internal libraries allowed.
- No major refactoring after solving the puzzle.
- If the comment was made after solving the puzzle, mark it as such.

Commits:

- `feat`: puzzle solutions.
- `refactor`: code changes outside of puzzles (`./run`).
- `chore`: other changes (`README.md`, `pyproject.toml`).

## Get Started

The entrypoint for the puzzles is `./run` (`./run --help`).

```sh
git clone https://github.com/sakhezech/aoc2026
cd aoc2026
uv sync --extra dev
source .venv/bin/activate
fate check
```
