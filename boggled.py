from typing import List, Tuple, Set

class TrieNode:
    def __init__(self, letter=None) -> None:
        self.letter = letter
        self.word_end=False
        self.children = dict()
        # add attributes for whether it is the end of a word and a collection of pointers to
        # next letters

    def __str__(self):
        if self.letter is not None:
            return(f"{self.letter}; word_end: {self.word_end} ")
        return(" ")

class Trie:
    def __init__(self) -> None:
        self.root=TrieNode()

    def generate_tree_from_file(self, suffix: str)->None:
        words = self._load_words()
        for word in words:
            if len(word)>len(suffix) and word[len(word)-len(suffix):]==suffix:
                trie_node=self.root
                index=len(word)-1
                while(index>=0):
                    letter=word[index]
                    if letter not in trie_node.children.keys():
                        trie_node.children[letter]=TrieNode(letter)
                    
                    trie_node=trie_node.children[letter]

                    index-=1

                trie_node.end_word=True
        


        #add code here to set up the TrieNode tree structure for the words
        

    # helper to load words. No modifications needed
    def _load_words(self):
        # words = ["ban", "stan", "man", "raman", "van", "gran"]
        words=[]
        with open("words.txt", "r", encoding="utf-8") as file:
            for line in file:
                word = line.strip()
                words.append(word)
        return words
    
    def print_tree(self, node=None, indent=""):
        if node is None:
            node = self.root

        print(indent + str(node))
        for child_letter, child_node in node.children.items():
            self.print_tree(child_node, indent + "  ")

# Implement the Boggled Solver. This Boggle has the following special properties:
# 1) All words returned should end in a specified suffix (i.e. encode the trie in reverse)
# 2) Board tiles may have more than 1 letter (e.g. "qu" or "an")
# 3) The number of times you can use the same tile in a word is variable
# Your implementation should account for all these properties.
class Boggled:

    def __init__(self) -> None:
        self.board=None
        self.max_uses_per_tile=None
        self.word_trie=Trie()
        self.all_words=set()

    # setup test initializes the game with the game board and the max number of times we can use each 
    # tile per word
    def setup_board(self, max_uses_per_tile: int, board:List[List[str]])->None:
        self.board=board
        self.max_uses_per_tile=max_uses_per_tile


    def get_use_list(self)->List[List[int]]:
        answer=list()
        for row in range(len(self.board)):
            sub_list=list()
            for col in range(len(self.board[0])):
                # sub_list.append(0)
                sub_list.append(self.max_uses_per_tile)              
            answer.append(sub_list)
        return answer




    # Returns a set of all words on the Boggle board that end in the suffix parameter string. Words can be found
    # in all 8 directions from a position on the board
    def get_all_words(self, suffix:str)->Set:
        use_matrix=self.get_use_list()
        self.all_words.clear()
        self.word_trie.generate_tree_from_file(suffix)
        for row in range(len(self.board)):
            for col in range(len(self.board[0])):
                # self.get_all_words_recursive(0, 0, self.word_trie.root, use_matrix, "")
                self.get_all_words_recursive_illegal(row, col,"", self.word_trie.root, use_matrix)
             
        return self.all_words


    # recursive helper for get_all_words. Customize parameters as needed; you will likely need params for 
    # at least a board position and tile
    def get_all_words_recursive(self, row: int, col: int, node: TrieNode, uses_per_letter: List[List[int]], word_built: str):
        if((row<0 or row==len(self.board) or col<0 or col==len(self.board[0])) or (uses_per_letter[row][col]==self.max_uses_per_tile) or (node.children.get(self.board[row][col][-1]) is None)):
            return
        
        for letter in range(len(self.board[row][col])-1,-1,-1):
            if self.board[row][col][letter] not in node.children:
                    return
            node=node.children[self.board[row][col][letter]]
            word_built+=self.board[row][col][letter]

        
        uses_per_letter[row][col]+=1

        if node.word_end:
            self.all_words.add(word_built[::-1])
        node.word_end=False
        
        self.get_all_words_recursive(row+1, col, node, uses_per_letter, word_built)
        self.get_all_words_recursive(row-1, col, node, uses_per_letter, word_built)
        self.get_all_words_recursive(row, col+1, node, uses_per_letter, word_built)
        self.get_all_words_recursive(row, col-1, node, uses_per_letter, word_built)

        self.get_all_words_recursive(row+1, col+1, node, uses_per_letter, word_built)
        self.get_all_words_recursive(row-1, col-1, node, uses_per_letter, word_built)
        self.get_all_words_recursive(row-1, col+1, node, uses_per_letter, word_built)
        self.get_all_words_recursive(row+1, col-1, node, uses_per_letter, word_built)

        uses_per_letter[row][col]-=1
  


    def get_all_words_recursive_illegal(self, row: int, col: int, word: str, node: TrieNode, num_times_tile_visited: List[List[int]]):
        #base cases
        #if index is out of the range of the board
        if (row<0 or row==len(self.board) or col<0 or col==len(self.board[0])):
            return    
        elif node.children.get(self.board[row][col][-1]) is None: 
            return
        #if the tile has been visited the maximum number of times
        elif num_times_tile_visited[row][col] == 0:
            return
        else:
            for i in range(len(self.board[row][col])-1, -1, -1):
                if self.board[row][col][i] not in node.children:
                    return
                node = node.children.get(self.board[row][col][i])
                word += self.board[row][col][i]

            num_times_tile_visited[row][col] -= 1
            if node.word_end:
                self.all_words.add(word[::-1])
            node.word_end = False

            # check every tile around the selected one
            self.get_all_words_recursive_illegal(row - 1, col - 1, word, node, num_times_tile_visited)
            self.get_all_words_recursive_illegal(row - 1, col, word, node, num_times_tile_visited)
            self.get_all_words_recursive_illegal(row - 1, col + 1, word, node, num_times_tile_visited)
            self.get_all_words_recursive_illegal(row, col - 1, word, node, num_times_tile_visited)
            self.get_all_words_recursive_illegal(row, col + 1, word, node, num_times_tile_visited)
            self.get_all_words_recursive_illegal(row + 1, col - 1, word, node, num_times_tile_visited)
            self.get_all_words_recursive_illegal(row + 1, col + 1, word, node, num_times_tile_visited)
            self.get_all_words_recursive_illegal(row + 1, col, word, node, num_times_tile_visited)

            num_times_tile_visited[row][col] += 1