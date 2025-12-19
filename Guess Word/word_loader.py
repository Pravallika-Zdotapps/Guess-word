# word_loader.py

def load_words(file_path="data/sowpods.txt"):
    """
    Loads words from a text file and returns them as a list.
    """
    with open(file_path, "r") as file:
        words = [line.strip().upper() for line in file]

    return words


def prepare_word_sets(words):
    """
    Separates words based on length.
    Returns a dictionary with difficulty levels.
    """
    word_sets = {
        "easy": [],    # 4-letter words
        "medium": [],  # 5-letter words
        "hard": []     # 6-letter words
    }

    for word in words:
        if len(word) == 4:
            word_sets["easy"].append(word)
        elif len(word) == 5:
            word_sets["medium"].append(word)
        elif len(word) == 6:
            word_sets["hard"].append(word)

    return word_sets

if __name__ == "__main__":
    words = load_words()
    sets = prepare_word_sets(words)

    print("Easy words:", len(sets["easy"]))
    print("Medium words:", len(sets["medium"]))
    print("Hard words:", len(sets["hard"]))
