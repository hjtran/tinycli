# tinycli

A simple text statistics tool for testing Cork workspaces.

## Usage

```bash
# Count lines, words, characters
python tinycli.py count myfile.txt

# Reverse text
python tinycli.py reverse myfile.txt

# Convert to uppercase
python tinycli.py upper myfile.txt
```

## Testing

```bash
pytest
```

## Known Issues

1. No support for reading from stdin
2. Missing `lower` command
3. No `--help` flag support
4. Missing character frequency command
5. No JSON output option
