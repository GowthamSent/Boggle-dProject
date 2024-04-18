from boggled import TrieNode, Trie, Boggled
from typing import List, Tuple, Set



board = [["z", "r", "a", "n"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"]]


b=Boggled()
b.setup_board(2, board)
# b.word_trie.print_tree()
print(b.get_all_words("an"))
r=set()
r.add("p")
