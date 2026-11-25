# 11.10

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def tree_diameter(self, root: TreeNode|None) -> int:
        """Find the diameter of the given tree.
        Args:
            root: root of the given binary tree
        Returns:
            int: diameter of the given tree
        Time complexity: O(n) - n = total number of nodes in given tree
        Space complexity: O(h) - h = height of the given tree
        """

        diameter = 0

        def height(node: TreeNode|None):
            nonlocal diameter

            if node is None:
                return 0

            left = height(node.left)
            right = height(node.right)

            diameter = max(diameter, left + right)

            return 1 + max(left, right)

        height(root)
        return diameter

s = Solution()

assert s.tree_diameter(TreeNode(1, TreeNode(2))) == 1