class TrieNode:
    """A node in the Trie tree."""
    def __init__(self):
        self.children: dict[str, 'TrieNode'] = {}   # char -> TrieNode
        self.is_end_of_word: bool = False


class Trie:
    """
    A case‑insensitive Trie (prefix tree) for efficient word storage
    and retrieval. All words are stored in lowercase.
    """

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        """
        Insert a word into the Trie.
        Raises TypeError if word is not a string.
        Raises ValueError if word is empty after stripping / lowercasing.
        """
        if not isinstance(word, str):
            raise TypeError(f"word must be a string, got {type(word).__name__}")
        cleaned = word.strip().lower()
        if not cleaned:
            raise ValueError("Cannot insert an empty string or whitespace-only word")
        current = self.root
        for char in cleaned:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
        current.is_end_of_word = True

    def search(self, word: str) -> bool:
        """Return True if the exact word exists in the Trie (case‑insensitive)."""
        if not isinstance(word, str):
            raise TypeError(f"word must be a string, got {type(word).__name__}")
        cleaned = word.strip().lower()
        if not cleaned:
            return False   # empty string can never be a stored word
        current = self.root
        for char in cleaned:
            if char not in current.children:
                return False
            current = current.children[char]
        return current.is_end_of_word

    def starts_with(self, prefix: str) -> bool:
        """
        Return True if any word in the Trie starts with the given prefix.
        Prefix is case‑insensitive.
        """
        if not isinstance(prefix, str):
            raise TypeError(f"prefix must be a string, got {type(prefix).__name__}")
        cleaned = prefix.strip().lower()
        if not cleaned:
            return False
        current = self.root
        for char in cleaned:
            if char not in current.children:
                return False
            current = current.children[char]
        return True

    def get_words_with_prefix(self, prefix: str) -> list[str]:
        """
        Return all stored words that start with the given prefix.
        Prefix is case‑insensitive. Uses an iterative DFS to avoid
        recursion limits on deep tries.
        """
        if not isinstance(prefix, str):
            raise TypeError(f"prefix must be a string, got {type(prefix).__name__}")
        cleaned = prefix.strip().lower()
        current = self.root
        for char in cleaned:
            if char not in current.children:
                return []
            current = current.children[char]

        # Iterative DFS using a stack
        result = []
        stack = [(current, cleaned)]
        while stack:
            node, word_so_far = stack.pop()
            if node.is_end_of_word:
                result.append(word_so_far)
            # Reverse to maintain insertion order (children are pushed reversed)
            for char, child_node in reversed(list(node.children.items())):
                stack.append((child_node, word_so_far + char))
        return result