from unittest import TestCase
from boggled import Boggled
from boggled import Trie

class BoggledStudentTests(TestCase):
    def setUp(self) -> None:
        return super().setUp()

    def test_trie(self):
        # write tests to make sure your trie is set up correctly (try finding real words and
        # make sure you can't find words that aren't real words)
        pass
    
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
        self.assertEqual(actual_words, expected_words)

        # add code here to test this simple board with "an" as the suffix.
        # Your solver should find the word "ran"
        

    def test_other_tests(self):
        # write whatever test cases you feel will help!  Here are a few suggestions for interesting cases:
        # -Multi-letter tiles on the board
        # -Multi-letter tiles that are also part of the suffix (e.g. a tile "in" where the suffix is "ing")
        # -Tile reuse (no multi-letter tiles) - a case for no tile reuse, and a case for tile reuse greater than 
        #           1 with single letters
        # -Tile reuse (with multi-letter tiles) - same case as above, but with multi-letter tiles!
        # -Big Board - a board that is larger than 4x4
        pass
