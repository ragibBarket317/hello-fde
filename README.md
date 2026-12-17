# hello-fde

My first Python project with `uv`: fetches a GitHub profile using `httpx`.

## Run

uv sync
uv run python -c "from hello_fde import main; main()"

## What I learned

- `src` layout and `pyproject.toml`
- Fail fast with `raise_for_status()`: a 404 otherwise becomes a confusing `KeyError`
- Handling GitHub API rate limits (403)
