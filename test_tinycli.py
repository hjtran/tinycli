"""Tests for tinycli."""
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest
from tinycli import count_stats, reverse_text, upper_text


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


def test_reverse_text():
    assert reverse_text("hello") == "olleh"
    assert reverse_text("") == ""


def test_upper_text():
    assert upper_text("hello") == "HELLO"
    assert upper_text("Hello World") == "HELLO WORLD"


def test_upper_text_empty():
    assert upper_text("") == ""


def test_upper_text_with_numbers_and_symbols():
    assert upper_text("hello123!@#") == "HELLO123!@#"


class TestUpperCLI:
    """Integration tests for the upper CLI command."""

    def test_upper_command_basic(self, tmp_path):
        test_file = tmp_path / "test.txt"
        test_file.write_text("hello world")

        result = subprocess.run(
            [sys.executable, "tinycli.py", "upper", str(test_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout.strip() == "HELLO WORLD"

    def test_upper_command_multiline(self, tmp_path):
        test_file = tmp_path / "test.txt"
        test_file.write_text("line one\nline two\n")

        result = subprocess.run(
            [sys.executable, "tinycli.py", "upper", str(test_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        # print() adds a trailing newline, so we strip and compare
        assert result.stdout.strip() == "LINE ONE\nLINE TWO"

    def test_upper_command_file_not_found(self, tmp_path):
        result = subprocess.run(
            [sys.executable, "tinycli.py", "upper", "/nonexistent/file.txt"],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        assert "not found" in result.stdout
