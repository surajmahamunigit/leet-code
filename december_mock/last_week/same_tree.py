# 1.08

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def same_tree(self, p: TreeNode|None, q: TreeNode|None) -> bool:
        """Find out if the given trees p and q are same tree or not.

        Args:
            p, q: given binary trees
        Returns:
            bool: True if the trees p and q are same, else False
        Time complexity: O(min(n1, n2)) - n1, n2 = total number of nodes in tree p and q
        Space complexity: O(min(h1, h2)) - h1, h2 = height of the tree p and q
        """

        if p is None and q is None:
            return True

        if p is None or q is None or p.val != q.val:
            return False

        return self.same_tree(p.left, q.left) and self.same_tree(p.right, q.right)

s = Solution()

assert s.same_tree(None, None) is True
assert s.same_tree(TreeNode(1), None) is False
assert s.same_tree(None, TreeNode(1)) is False
assert s.same_tree(p=TreeNode(1), q=TreeNode(1)) is True
assert s.same_tree(p=TreeNode(1, TreeNode(2)), q=TreeNode(2)) is False
assert s.same_tree(p=TreeNode(1, TreeNode(2), TreeNode(3)), q=TreeNode(1)) is False
assert s.same_tree(p=TreeNode(1, TreeNode(2), TreeNode(3)), q=TreeNode(1, TreeNode(2), TreeNode(3))) is True
print("all tests passed")