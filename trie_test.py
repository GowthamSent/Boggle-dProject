from boggled import TrieNode
from typing import List, Tuple, Set



class Trie_Sim:
    def __init__(self) -> None:
        self.root=TrieNode()
    
    def return_node_with_child(self, letter: str, node: TrieNode)->TrieNode:
        for child in node.children:
            if child.letter==letter:
                return child
        return None  

    def generate_tree_from_word(self, word:str)->None:
        trie_node=self.root
        index=len(word)-1
        while(index>=0):
            letter=word[index]
            if(self.return_node_with_child(letter, trie_node)!=None): #letter exists! go to that node
                trie_node=self.return_node_with_child(letter, trie_node)
            else: #create new child node and go there!
                new_node=TrieNode(letter)
                trie_node.children.add(new_node)
                trie_node=new_node

            index-=1

            if index==-1: #no two words are the same, so the ending 
                trie_node.end_word=True
            
        
            


    def print_trie(self, node=None, indent="") -> None:
        if node is None:
            node = self.root

        print(indent + str(node))
        for child in node.children:
            self.print_trie(child, indent + "  ")

        #add code here to set up the TrieNode tree structure for the words

t_sim_test=Trie_Sim()
t_sim_test.generate_tree_from_word("cat")
t_sim_test.generate_tree_from_word("bat")
t_sim_test.generate_tree_from_word("scat")
t_sim_test.generate_tree_from_word("rabbit")


t_sim_test.print_trie()


