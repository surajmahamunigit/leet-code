# 12.37

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def is_subtree(self, root: TreeNode|None, subroot: TreeNode|None) -> bool:
        """Find out if the given tree subroot is subtree of root.

        Args:
            root: tree to look within
            subroot: tree to look for
        Returns:
            bool: True if one tree is subtree of another, else False
        Time complexity: O(mn) - m, n = total number of nodes in tree root and subroot
        Space complexity: O(h1+h2) - h1, h2 = height of tree root and subroot
        """

        if root is None:
            return False

        if subroot is None:
            return True

        if self.is_sametree(root, subroot):
            return True

        return self.is_subtree(root.left, subroot) or self.is_subtree(root.right, subroot)

    def is_sametree(self, p: TreeNode|None, q: TreeNode|None) -> bool:
        """Find out if the given trees are same or not."""

        if p is None and q is None:
            return True

        if p is None or q is None or p.val != q.val:
            return False

        return self.is_sametree(p.left, q.left) and self.is_sametree(p.right, q.right)

s = Solution()

assert s.is_subtree(None, None) is False
assert s.is_subtree(TreeNode(1), None) is True
assert s.is_subtree(TreeNode(1), TreeNode(1)) is True
assert s.is_subtree(TreeNode(1), TreeNode(2)) is False
assert s.is_subtree(TreeNode(1, TreeNode(2)), TreeNode(1, TreeNode(2))) is True
assert s.is_subtree(TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3)), TreeNode(2, TreeNode(4), TreeNode(5))) is True
assert s.is_subtree(TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3)), TreeNode(2, TreeNode(3), TreeNode(5))) is False
print("all tests passed")