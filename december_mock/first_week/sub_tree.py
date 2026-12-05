# 12.42

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def is_subtree(self, p: TreeNode|None, q:TreeNode|None) -> bool:
        """find out if the q is subtree of p.

        Args:
            p: tree to check within
            q: subtree to check for
        Returns:
            bool: True if q is subtree of p, else False
        Time complexity: O(n1*n2) - n1, n2 = total number of nodes in p and q
        Space complexity: O(h1) - h1, h2 = height tree p and q
        """

        if p is None:
            return False
        if q is None:
            return True
        if self.is_same_tree(p, q):
            return True

        return self.is_subtree(p.left, q) or self.is_subtree(p.right, q)

    def is_same_tree(self, m: TreeNode|None, n: TreeNode|None) -> bool:
        """find out if both the trees are same or not."""

        if m is None and n is None:
            return True
        if m is None or n is None or m.val != n.val:
            return False

        return self.is_same_tree(m.left, n.left) and self.is_same_tree(m.right, n.right)

s = Solution()


assert s.is_subtree(None, TreeNode(2)) is False
assert s.is_subtree(TreeNode(1, TreeNode(2)), TreeNode(2)) is True
assert s.is_subtree(TreeNode(1, TreeNode(2)), TreeNode(1, TreeNode(2))) is True
assert s.is_subtree(TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3)), TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))) is True

print("all tests passed")