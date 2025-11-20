import pytest
from string_utils import is_palindrome, word_count, capitalize_words

def test_is_palindrome_true():
    assert is_palindrome("Tenet") is True

def test_is_palindrome_false():
    assert is_palindrome("Hello") is False

def test_word_count_and_capitalize():
    s = "hello world"
    assert word_count(s) == 2
    assert capitalize_words(s) == "Hello World"
