from Node import Node

"""
Tree
----------

This class represents the Tree used to model our dwarven mine. 

Each Tree consists of the following properties:
	- root: The root of the Tree

The class also supports the following functions:
	- put(node_a, node_b): Adds node_b as the last child of node_a
	- move_subtree(node_a, node_b): Move node_a to the last child of node_b. Update k_sum
	- melt_subtree(node): Removes the subtree of the node and updates the node's gold with the sum of the gold in its subtree. Update k_sum

Your task is to complete the following functions which are marked by the TODO comment.
Note that your modifications to the structure of the tree should be correctly updated in the underlying Node class!
You are free to add properties and functions to the class as long as the given signatures remain identical.
"""


class Tree:
    def __init__(self, root: Node = None) -> None:
        """
        The constructor for the Tree class.
        :param root: The root node of the Tree.
        """
        self.root = root
    
    def put(self, node_a: Node, node_b: Node) -> None:
        """
        Adds node_b as the last child of node_a.
        :param node_a: The node to add the child to.
        :param node_b: The child to add to the node.
        """
        node_a.add_child(node_b)
    
    def move_subtree(self, node_a: Node, node_b: Node) -> None:
        """
        The subtree rooted at node_a is made into a child of node_b.
        :param node_a: The root of the subtree to move.
        :param node_b: The node to add the subtree to.
        """
        if node_a.parent:  
            node_a.parent.children.remove(node_a)
            node_a.parent.update_k_sum()

        node_b.add_child(node_a)  
        node_b.update_k_sum()
    
    def melt_subtree(self, node_a: Node) -> None:
        """
        Removes the subtree rooted at node_a and updates the gold value of node_a
        with the sum of the gold in its (removed) subtree.
        """
        def subtree_gold_sum(node: Node) -> int:
            """Helper function to calculate the sum of gold in a subtree."""
            total_gold = node.gold
            for child in node.children:
                total_gold += subtree_gold_sum(child)
            return total_gold

        total_gold = subtree_gold_sum(node_a)

        node_a.children = []

        node_a.update_gold(total_gold)

        node_a._update_k_sum()

