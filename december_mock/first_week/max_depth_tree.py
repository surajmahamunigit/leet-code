# 10.56

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def max_depth(self, root: TreeNode|None) -> int:
        """Find the maximum depth of the given binary tree.

        Args:
            root: root node of the given binary tree
        Returns:
            int: maximum depth of the given binary tree
        Time complexity: O(n) - n = total number of nodes in tree
        Space complexity: O(h) - h = height of the given tree
        """
        if root is None:
            return 0

        left = self.max_depth(root.left)
        right = self.max_depth(root.right)

        return 1 + max(left, right)

s = Solution()

assert s.max_depth(None) == 0
assert s.max_depth(TreeNode(1)) == 1
assert s.max_depth(TreeNode(1, TreeNode(2))) == 2
assert s.max_depth(TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))) == 3

print("all tests passed")