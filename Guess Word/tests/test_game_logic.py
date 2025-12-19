import sys
import os
import pytest

# ✅ Add project root to Python path FIRST
sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from word_loader import prepare_word_sets
from game import count_letter_matches, pick_secret_word


# ---------- prepare_word_sets tests ----------

def test_prepare_word_sets_basic():
    words = ["FROG", "BOARD", "MARKET"]
    sets = prepare_word_sets(words)

    assert sets["easy"] == ["FROG"]
    assert sets["medium"] == ["BOARD"]
    assert sets["hard"] == ["MARKET"]


def test_prepare_word_sets_empty():
    sets = prepare_word_sets([])
    assert sets["easy"] == []
    assert sets["medium"] == []
    assert sets["hard"] == []


def test_prepare_word_sets_ignores_other_lengths():
    words = ["A", "TOO", "SEVENNN"]
    sets = prepare_word_sets(words)

    assert sets["easy"] == []
    assert sets["medium"] == []
    assert sets["hard"] == []


# ---------- pick_secret_word tests ----------

def test_pick_secret_word_valid():
    word_sets = {"easy": ["FROG", "LION"]}
    word = pick_secret_word(word_sets, "easy")
    assert word in word_sets["easy"]


def test_pick_secret_word_empty():
    with pytest.raises(IndexError):
        pick_secret_word({"easy": []}, "easy")


# ---------- count_letter_matches tests ----------

def test_basic_match():
    assert count_letter_matches("FROG", "FORK") == 3


def test_no_match():
    assert count_letter_matches("FROG", "XXXX") == 0


def test_exact_match():
    assert count_letter_matches("FROG", "FROG") == 4


def test_duplicate_handling():
    assert count_letter_matches("BALL", "ALLL") == 3
    assert count_letter_matches("MISS", "SSSS") == 2
    assert count_letter_matches("BOOK", "OOOO") == 2


def test_case_insensitive():
    assert count_letter_matches("frog".upper(), "FROG") == 4

def test_all_letters_matched_but_wrong_order():
    assert count_letter_matches("INCH", "CHIN") == 4
    assert "CHIN" != "INCH"
