from unittest import TestCase
from boggled import TrieNode, Trie, Boggled
from typing import List, Tuple, Set

class BoggledStudentTests(TestCase):
    def setUp(self) -> None:
        return super().setUp()

    def test_simple_board(self):
        board =         [["z", "r", "a", "n"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"]]
        b=Boggled()
        b.setup_board(1, board)
        # b.word_trie.generate_tree_from_file("at")
        # b.word_trie.print_tree()
        actual_words = b.get_all_words("an")
        expected_words = {"ran"}
        self.assertEqual(len(actual_words), 1)
        # a="pizza"
        # print(a[-1])


