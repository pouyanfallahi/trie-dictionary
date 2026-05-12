# Trie Dictionary

A fast, **Trie-based dictionary** implementation in Python for efficient word storage, exact lookup, prefix search, and autocomplete suggestions.  
Built with a focus on clarity, robustness, and real‑world usability.

![Python](https://img.shields.io/badge/Python-3.6%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Table of Contents

- [Features](#features)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Installation & Usage](#installation--usage)
  - [Prerequisites](#prerequisites)
  - [Running the Demo](#running-the-demo)
  - [Using the Trie in Your Own Code](#using-the-trie-in-your-own-code)
- [Dataset](#dataset)
- [API Reference](#api-reference)
- [Design Decisions](#design-decisions)
- [Contributing](#contributing)
- [License](#license)

---

## Features

- ✅ **Exact word search** – O(L) time complexity (L = word length), independent of dictionary size.
- ✅ **Prefix check** – quickly test if any word starts with a given prefix.
- ✅ **Autocomplete** – retrieve all stored words matching a prefix.
- ✅ **Case‑insensitive** – all input is normalised to lowercase; whitespace is trimmed.
- ✅ **Robust input validation** – rejects empty strings, whitespace‑only words, and non‑string types with clear error messages.
- ✅ **Iterative DFS** – avoids recursion‑limit issues, safe even for extremely long words.
- ✅ **Modular design** – data structure (`trie.py`), file loader (`loader.py`), and demo script (`main.py`) are cleanly separated.
- ✅ **Ready to test** – includes the **Google 10,000 most common English words** as the default dataset.

---

## How It Works

A **Trie** (pronounced “try”, from *retrieval*) is a tree‑like data structure where each node represents a single character.  
Words are formed by traversing paths from the root to a node that marks the end of a valid word.
