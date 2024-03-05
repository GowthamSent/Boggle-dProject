from unittest import TestCase
from boggled import Boggled

class BoggledStudentTests(TestCase):
    def setUp(self) -> None:
        return super().setUp()

    def test_simple_board(self):
        board = [["z", "z", "a", "n"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"],
                 ["z", "z", "z", "z"]]

