#!/usr/bin/env python3
"""
tinycli - A simple text statistics tool.

Usage:
    tinycli count <file>
    tinycli reverse <file>
    tinycli upper <file>
    tinycli hello
"""
import sys


def count_stats(text):
    """Count lines, words, and characters in text."""
    lines = text.count('\n')
    words = len(text.split())
    chars = len(text)
    return lines, words, chars


def reverse_text(text):
    """Reverse the text."""
    return text[::-1]


def upper_text(text):
    """Convert text to uppercase."""
    return text.upper()


def hello():
    """Return hello world message."""
    return "hello world"


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    command = sys.argv[1]

    # Handle commands that don't need a file
    if command == 'hello':
        print(hello())
        return

    # Commands that require a file
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    filename = sys.argv[2]

    try:
        with open(filename, 'r') as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        sys.exit(1)

    if command == 'count':
        lines, words, chars = count_stats(text)
        print(f"Lines: {lines}")
        print(f"Words: {words}")
        print(f"Characters: {chars}")
    elif command == 'reverse':
        print(reverse_text(text))
    elif command == 'upper':
        print(upper_text(text))
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)


if __name__ == '__main__':
    main()
