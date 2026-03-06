from Node import Node
from Tree import Tree

import unittest


def assert_equal(got, expected, msg):
    """
    Simple assert helper
    """
    assert expected == got, \
        "[{}] Expected: {}, got: {}".format(msg, expected, got)


class SampleTreeTestCases(unittest.TestCase):
    def setUp(self):
        """Set up the tree to be used throughout the test."""
        k = 1
        self.A = Node(5, k)
        self.B = Node(2, k)
        self.C = Node(3, k)
        self.D = Node(5, k)
        self.E = Node(9, k)
        self.tree = Tree(self.A)
        self.tree.put(self.B, self.E)
        self.tree.put(self.A, self.B)
        self.tree.put(self.A, self.C)
        self.tree.put(self.A, self.D)

    def test_construction(self):
        """Test that the sample tree has been correctly constructed."""
        assert_equal(self.A.is_external(), False, "A is not external")
        assert_equal(self.B.is_external(), False, "B is not external")
        assert_equal(self.C.is_external(), True, "C is external")
        assert_equal(self.D.is_external(), True, "D is external")
        assert_equal(self.E.is_external(), True, "E is external")

    def test_melt_subtree(self):
        """Test that melt_subtree() works correctly."""
        self.tree.melt_subtree(self.B)
        assert_equal(self.B.gold, 11, "B should have melted gold sum")
        assert_equal(self.B.return_k_sum(), 11, "B's k_sum should reflect the melted sum")
        assert_equal(self.A.return_k_sum(), 11, "A's k_sum should be updated after melt")

    def test_move_subtree(self):
        """Test that move_subtree() works correctly."""
        self.tree.move_subtree(self.D, self.B)
        assert_equal(self.B.get_children(), [self.E, self.D], "B should have D as child after move")
        assert_equal(self.A.get_children(), [self.B, self.C], "A should have B and C as children after move")
        assert_equal(self.A.return_k_sum(), 9, "A's k_sum should reflect the updated subtree")

if __name__ == '__main__':
    unittest.main()
