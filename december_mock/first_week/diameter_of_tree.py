# 11.25

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def tree_diameter(self, root:TreeNode|None) -> int:
        """Find the diameter of the tree.

        Args:
            root: root node of the given binary tree
        Returns:
            int: diameter of the given binary tree
        Time complexity: O(n) - n = total number of nodes in tree
        Space complexity: O(h) - h = height of the given binary tree
        """

        diameter = 0

        def dfs(node):
            nonlocal diameter

            if node is None:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)

            diameter = max(diameter, left + right)

            return 1 + max(left, right)

        dfs(root)
        return diameter

s = Solution()

assert s.tree_diameter(None) == 0
assert s.tree_diameter(TreeNode(1)) == 0
assert s.tree_diameter(TreeNode(1,TreeNode(2))) == 1
assert s.tree_diameter(TreeNode(1, TreeNode(2), TreeNode(3))) == 2
assert s.tree_diameter(TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))) == 3

print("all tests passed")
