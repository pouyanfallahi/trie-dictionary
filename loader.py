from trie import Trie


def load_dictionary(trie: Trie, filepath: str, filter_alpha: bool = False) -> int:
    """
    Load words from a text file into the given Trie.
    - One word per line (leading/trailing whitespace stripped).
    - Empty lines and whitespace‑only lines are ignored.
    - Words are automatically lowercased during insertion.
    - If filter_alpha is True, only alphabetic words are inserted.
    Returns the number of words successfully inserted.
    """
    if not isinstance(trie, Trie):
        raise TypeError(f"First argument must be a Trie instance, got {type(trie).__name__}")

    inserted = 0
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                word = line.strip()
                if not word:               # skip blank lines
                    continue
                if filter_alpha and not word.isalpha():
                    continue               # skip words with numbers/punctuation
                # trie.insert() already lowercases, but it's safe to call as-is
                trie.insert(word)
                inserted += 1
    except FileNotFoundError:
        raise FileNotFoundError(f"Dictionary file not found: {filepath}")
    except UnicodeDecodeError:
        raise ValueError(f"File '{filepath}' is not a valid UTF-8 text file.")
    return inserted