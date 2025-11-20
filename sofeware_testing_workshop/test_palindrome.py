from palindrome import is_palindrome

def test_palindrome_true():
    assert is_palindrome("level") is True
    assert is_palindrome("A man a plan a canal Panama") is True

def test_palindrome_false():
    assert is_palindrome("hello") is False
    assert is_palindrome("test") is False

def test_empty_string():
    assert is_palindrome("") is True  # 空字符串视为回文（可选逻辑，可调整）