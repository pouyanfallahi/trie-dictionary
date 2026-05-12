from trie import Trie
from loader import load_dictionary


def main():
    trie = Trie()
    count = load_dictionary(trie, "words.txt")
    print(f"Loaded {count} words from words.txt\n")

    # 1. Exact search (case‑insensitive)
    print("--- Exact search ---")
    for term in ["cat", "Cat", "CAT", "  dog ", "do", "door", "Punctuation!"]:
        try:
            result = trie.search(term)
            print(f"  search({term!r}) -> {result}")
        except (TypeError, ValueError) as e:
            print(f"  search({term!r}) raised {type(e).__name__}: {e}")

    # 2. Prefix check
    print("\n--- Prefix check ---")
    for prefix in ["ca", "CA", "do", "   z", "Punc"]:
        try:
            result = trie.starts_with(prefix)
            print(f"  starts_with({prefix!r}) -> {result}")
        except (TypeError, ValueError) as e:
            print(f"  starts_with({prefix!r}) raised {type(e).__name__}: {e}")

    # 3. Autocomplete
    print("\n--- Autocomplete ---")
    for prefix in ["ca", "do", "z", "", "punc"]:
        try:
            words = trie.get_words_with_prefix(prefix)
            print(f"  get_words_with_prefix({prefix!r}) -> {words}")
        except (TypeError, ValueError) as e:
            print(f"  get_words_with_prefix({prefix!r}) raised {type(e).__name__}: {e}")

    # 4. Edge cases: invalid inputs
    print("\n--- Edge-case handling ---")
    try:
        trie.insert(None)
    except TypeError as e:
        print(f"  insert(None) -> TypeError: {e}")

    try:
        trie.insert("")
    except ValueError as e:
        print(f"  insert('') -> ValueError: {e}")

    # Insert a very long word to prove iterative DFS works
    long_word = "a" * 1000
    trie.insert(long_word)
    print(f"  Inserted very long word (len={len(long_word)}). Search returns: {trie.search(long_word)}")
    print(f"  get_words_with_prefix('a' * 10) includes it: {long_word in trie.get_words_with_prefix('a' * 10)}")


if __name__ == "__main__":
    main()