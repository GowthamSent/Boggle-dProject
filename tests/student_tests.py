from unittest import TestCase
from boggled import Boggled

class BoggledStudentTests(TestCase):
    def setUp(self) -> None:
        return super().setUp()

    def test_simple_board(self):
        board = [["a", "t", "a", "r"],
                 ["e", "h", "n", "i"],
                 ["s", "f", "o", "t"],
                 ["l", "v", "a", "t"]]

