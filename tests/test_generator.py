import re

import pytest

from genpass.generator import generate_passphrase, generate_password


def test_password_default_length():
    pw = generate_password()
    assert len(pw) == 16


def test_password_custom_length():
    pw = generate_password(length=32)
    assert len(pw) == 32


def test_password_respects_min_length():
    with pytest.raises(ValueError):
        generate_password(length=3)


def test_password_no_symbols():
    pw = generate_password(length=24, use_symbols=False)
    assert re.fullmatch(r"[A-Za-z0-9]+", pw)


def test_password_only_digits():
    pw = generate_password(length=12, use_upper=False, use_lower=False, use_symbols=False)
    assert re.fullmatch(r"[0-9]+", pw)


def test_password_avoid_ambiguous():
    pw = generate_password(length=64, avoid_ambiguous=True)
    assert not any(c in pw for c in "O0Il1|`'\"")


def test_password_rejects_empty_charset():
    with pytest.raises(ValueError):
        generate_password(use_upper=False, use_lower=False, use_digits=False, use_symbols=False)


def test_passphrase_word_count():
    phrase = generate_passphrase(words=5)
    assert len(phrase.split("-")) == 5


def test_passphrase_custom_separator():
    phrase = generate_passphrase(words=4, separator=".")
    assert "." in phrase
    assert len(phrase.split(".")) == 4


def test_passphrase_capitalize():
    phrase = generate_passphrase(words=3, capitalize=True)
    assert all(word[0].isupper() for word in phrase.split("-"))


def test_passphrase_include_number():
    phrase = generate_passphrase(words=4, include_number=True)
    assert re.search(r"\d{2}", phrase)


def test_passphrase_min_words():
    with pytest.raises(ValueError):
        generate_passphrase(words=1)


def test_passphrase_words_are_unique():
    for _ in range(30):
        words = generate_passphrase(words=6).split("-")
        assert len(set(words)) == 6


def test_passphrase_rejects_empty_separator():
    with pytest.raises(ValueError):
        generate_passphrase(separator="")


def test_word_list_is_large_and_unique():
    from genpass.generator import WORD_LIST
    assert len(WORD_LIST) == len(set(WORD_LIST))
    assert len(WORD_LIST) >= 500
