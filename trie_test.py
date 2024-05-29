from unittest import TestCase
from boggled import TrieNode, Trie, Boggled
from typing import List, Tuple, Set

board =   [["z", "z", "an", "z"],
            ["z", "r", "z", "z"],
            ["z", "z", "z", "z"],
            ["z", "z", "z", "z"]]
b=Boggled()
b.setup_board(4, board)
# b.word_trie.generate_tree_from_file("at")
# b.word_trie.print_tree()
actual_words = b.word_trie._load_words()

longest_er_word=actual_words[0]
for word in actual_words:
    if word.endswith("er"):
        if len(word)>len(longest_er_word):
            longest_er_word = word

print(longest_er_word)
# a="pizza"
# print(a[-1])


