from unittest import TestCase
from boggled import Boggled
from boggled import Trie, TrieNode

class BoggledStudentTests(TestCase):
    def setUp(self) -> None:
        return super().setUp()

    def word_in_node(self, word: str, node: Trie):
        cur_node:TrieNode=node.root
        for char in range(len(word)-1,-1,-1):
            if word[char] in cur_node.children:
                cur_node=cur_node.children[word[char]]
            else:
                return False
        return True



    def test_trie(self):
        # write tests to make sure your trie is set up correctly (try finding real words and
        # make sure you can't find words that aren't real words)
        bg=Boggled()
        bg.word_trie.generate_tree_from_file("er")
        self.assertTrue(self.word_in_node("runner", bg.word_trie))
        self.assertFalse(self.word_in_node("brewing", bg.word_trie))
        self.assertFalse(self.word_in_node("ghfher", bg.word_trie))
        self.assertTrue("r" in bg.word_trie.root.children)
        self.assertTrue("e" in bg.word_trie.root.children['r'].children)
        self.assertTrue("v" in bg.word_trie.root.children['r'].children['e'].children)
        self.assertTrue(self.word_in_node("zoogeographer", bg.word_trie))
        self.assertTrue(self.word_in_node("electrodynamometer", bg.word_trie))

    # add code here to test this simple board with "an" as the suffix.
    # Your solver should find the word "ran"
    def test_simple_board(self):
        board = [["z", "r", "a", "n"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"]]
        b=Boggled()
        b.setup_board(1, board)
        # b.word_trie.generate_tree_from_file("at")
        # b.word_trie.print_tree()
        actual_words = b.get_all_words("an")
        expected_words = {"ran"}
        self.assertTrue("ran" in actual_words)

        
        

    def test_other_tests(self):
        # write whatever test cases you feel will help!  Here are a few suggestions for interesting cases:
        # -Multi-letter tiles on the board
        # -Multi-letter tiles that are also part of the suffix (e.g. a tile "in" where the suffix is "ing")
        # -Tile reuse (no multi-letter tiles) - a case for no tile reuse, and a case for tile reuse greater than 
        #           1 with single letters
        # -Tile reuse (with multi-letter tiles) - same case as above, but with multi-letter tiles!
        # -Big Board - a board that is larger than 4x4
        board =  [["bl", "a", "b", "n"],
                 ["a", "z", "k", "z"],
                 ["gl", "ing", "z", "z"],
                 ["z", "o", "w", "z"]]
        b=Boggled()
        b.setup_board(1, board)
        actual_words = b.get_all_words("ing")
        self.assertTrue("baking" in actual_words)
        self.assertTrue("glazing" in actual_words)
        self.assertTrue("glowing" in actual_words)
        self.assertEqual(len(actual_words), 12, str(len(actual_words))+" is not equal to 12")
        

        board = [["i", "k", "b", "b", "c", "a"],
                 ["j", "d", "v", "b", "c", "a"],
                 ["a", "e", "b", "b", "c", "a"],
                 ["qu", "i", "r", "b", "x", "a"],
                 ["l", "a", "z", "ing", "c", "p"],
                 ["a", "g", "b", "b", "c", "a"]]

        b.setup_board(3, board)
        actal_words = b.get_all_words("ing")
        self.assertTrue("liberalizing" in actal_words)
        self.assertTrue("requiring" in actal_words)
        self.assertTrue("ribbing" in actal_words)    
        self.assertTrue("garbing" in actal_words)    
        self.assertTrue("bibbing" in actal_words)   
        self.assertTrue("adverbializing" in actal_words)    
 

