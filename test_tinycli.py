"""Tests for tinycli."""
import pytest
import tempfile
import os
from tinycli import count_stats, reverse_text, upper_text, main
import sys


# Tests for count_stats
def test_count_stats_empty():
    lines, words, chars = count_stats("")
    assert lines == 0
    assert words == 0
    assert chars == 0


def test_count_stats_simple():
    text = "hello world\n"
    lines, words, chars = count_stats(text)
    assert lines == 1
    assert words == 2
    assert chars == 12


def test_count_stats_multiple_lines():
    text = "line one\nline two\nline three\n"
    lines, words, chars = count_stats(text)
    assert lines == 3
    assert words == 6
    assert chars == 29


def test_count_stats_no_trailing_newline():
    text = "hello world"
    lines, words, chars = count_stats(text)
    assert lines == 0
    assert words == 2
    assert chars == 11


def test_count_stats_whitespace():
    text = "  hello   world  \n"
    lines, words, chars = count_stats(text)
    assert lines == 1
    assert words == 2
    assert chars == 18


# Tests for reverse_text
def test_reverse_text():
    assert reverse_text("hello") == "olleh"
    assert reverse_text("") == ""


def test_reverse_text_with_spaces():
    assert reverse_text("hello world") == "dlrow olleh"


def test_reverse_text_with_newlines():
    assert reverse_text("hello\nworld") == "dlrow\nolleh"


def test_reverse_text_palindrome():
    assert reverse_text("racecar") == "racecar"


# Tests for upper_text
def test_upper_text():
    assert upper_text("hello") == "HELLO"
    assert upper_text("Hello World") == "HELLO WORLD"


def test_upper_text_empty():
    assert upper_text("") == ""


def test_upper_text_already_upper():
    assert upper_text("HELLO") == "HELLO"


def test_upper_text_mixed():
    assert upper_text("HeLLo WoRLd!") == "HELLO WORLD!"


def test_upper_text_numbers_and_symbols():
    assert upper_text("hello123!@#") == "HELLO123!@#"


# Integration tests for main()
def test_main_count_command(capsys):
    """Test the count command with a real file."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False,
                                     suffix='.txt') as f:
        f.write("hello world\ntest line\n")
        temp_file = f.name

    try:
        sys.argv = ['tinycli', 'count', temp_file]
        main()
        captured = capsys.readouterr()
        assert "Lines: 2" in captured.out
        assert "Words: 4" in captured.out
        assert "Characters: 22" in captured.out
    finally:
        os.unlink(temp_file)


def test_main_reverse_command(capsys):
    """Test the reverse command with a real file."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False,
                                     suffix='.txt') as f:
        f.write("hello")
        temp_file = f.name

    try:
        sys.argv = ['tinycli', 'reverse', temp_file]
        main()
        captured = capsys.readouterr()
        assert "olleh" in captured.out
    finally:
        os.unlink(temp_file)


def test_main_upper_command(capsys):
    """Test the upper command with a real file."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False,
                                     suffix='.txt') as f:
        f.write("hello world")
        temp_file = f.name

    try:
        sys.argv = ['tinycli', 'upper', temp_file]
        main()
        captured = capsys.readouterr()
        assert "HELLO WORLD" in captured.out
    finally:
        os.unlink(temp_file)


def test_main_file_not_found(capsys):
    """Test behavior when file doesn't exist."""
    sys.argv = ['tinycli', 'count', 'nonexistent_file.txt']
    with pytest.raises(SystemExit) as exc_info:
        main()
    assert exc_info.value.code == 1
    captured = capsys.readouterr()
    assert "not found" in captured.out


def test_main_unknown_command(capsys):
    """Test behavior with unknown command."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False,
                                     suffix='.txt') as f:
        f.write("test")
        temp_file = f.name

    try:
        sys.argv = ['tinycli', 'invalid', temp_file]
        with pytest.raises(SystemExit) as exc_info:
            main()
        assert exc_info.value.code == 1
        captured = capsys.readouterr()
        assert "Unknown command" in captured.out
    finally:
        os.unlink(temp_file)


def test_main_insufficient_args(capsys):
    """Test behavior with insufficient arguments."""
    sys.argv = ['tinycli']
    with pytest.raises(SystemExit) as exc_info:
        main()
    assert exc_info.value.code == 1
    captured = capsys.readouterr()
    assert "Usage:" in captured.out
