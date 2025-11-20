def is_palindrome(s: str) -> bool:
    s = s.lower().replace(" ", "")
    return s == s[::-1]

def word_count(s: str) -> int:
    return len(s.split()) if s else 0

def capitalize_words(s: str) -> str:
    return " ".join(w.capitalize() for w in s.split())
