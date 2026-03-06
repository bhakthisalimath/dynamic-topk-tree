"""
Tree Node
----------

This class represents an individual Node in a Tree. 

Each Node consists of the following properties:
	- children: List of child Nodes
	- parent: Pointer to the parent Node in the tree
	- gold: The gold at this point
	- k_sum: The sum of the k highest gold values in the subtree rooted at this node

The class also supports the following functions:
	- add_child(Node): Adds the given Node as a child
	- is_external(): Returns True if the Node is a leaf node
	- get_children(): Returns the children of this node
	- update_gold(int): Updates the gold value at this node to the given value
	- return_k_sum(): Returns the k_sum at this node

Your task is to complete the following functions which are marked by the TODO comment.
Note that your Node should automatically update the k_sum when the subtree changes (if branches change or gold values are updated!)
You are free to add properties and functions to the class as long as the given signatures remain identical
"""


class Node:
    def __init__(self, gold: int, k: int) -> None:
        self.children = []
        self.parent = None
        self.gold = gold
        self.k = k
        self.k_sum = gold  
    
    def add_child(self, node: 'Node') -> None:
        node.parent = self  
        self.children.append(node)  
        self._update_k_sum()  
    
    def is_external(self) -> bool:
        return len(self.children) == 0
    
    def update_gold(self, gold: int) -> None:
        self.gold = gold
        self.update_k_sum()  
    
    def get_children(self) -> list['Node']:
        return self.children
    
    def return_k_sum(self) -> int:
        return self.k_sum
    
    def _update_k_sum(self) -> None:
        all_gold_values = [self.gold]
        
        for child in self.children:
            all_gold_values.extend(child._collect_all_gold_values())
        
        all_gold_values.sort(reverse=True)
        self.k_sum = sum(all_gold_values[:self.k])
        
        if self.parent:
            self.parent._update_k_sum()

    def update_k_sum(self) -> None:
        """
        Public method that can be called externally to update the k_sum.
        Delegates to the private _update_k_sum method.
        """
        self._update_k_sum()

    def _collect_all_gold_values(self) -> list[int]:
        """
        Helper method to collect all gold values in the subtree rooted at this node.
        """
        values = [self.gold]
        for child in self.children:
            values.extend(child._collect_all_gold_values())
        return values
