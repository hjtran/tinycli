"""Tests for tinycli."""
import pytest
from tinycli import count_stats, reverse_text, upper_text, word_count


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


def test_word_count_empty():
    assert word_count("") == 0


def test_word_count_simple():
    assert word_count("hello world") == 2


def test_word_count_multiline():
    text = "hello world\nfoo bar baz\n"
    assert word_count(text) == 5


def test_word_count_extra_whitespace():
    text = "  hello   world  \n\n  foo  "
    assert word_count(text) == 3
