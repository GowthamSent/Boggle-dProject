from boggled import TrieNode, Trie, Boggled
from typing import List, Tuple, Set



board =         [["z", "r", "a", "n"],
                 ["b", "z", "z", "z"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"]]


b=Boggled()
b.setup_board(2, board)
b.word_trie.generate_tree_from_file("at")
# b.word_trie.print_tree()
print(b.get_all_words("n"))
a="pizza"
print(a[-1])
