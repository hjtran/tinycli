# Claude Instructions for tinycli

This is a simple Python CLI tool for text processing.

## Project Structure

- `tinycli.py` - Main CLI application
- `test_tinycli.py` - Pytest tests
- `pyproject.toml` - Project configuration

## Development

Run tests:
```bash
pytest -v
```

Run the CLI:
```bash
python tinycli.py count README.md
```

## Code Style

- Keep it simple - this is intentionally a minimal project
- Add tests for any new functionality
- Use type hints where appropriate
