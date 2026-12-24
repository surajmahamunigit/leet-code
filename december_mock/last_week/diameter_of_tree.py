
# 11.47

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def tree_diameter(self, root: TreeNode|None) -> int:
        """Find the diameter of the given tree.

        Args:
            root: given binary tree
        Returns:
             int: diameter of the given tree
        Time complexity: O(n) - n = total number of nodes in the tree
        Space complexity: O(h) - n = height of the tree
        """
        diameter = 0

        def dfs(node):
            if node is None:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)
            nonlocal diameter
            diameter = max(diameter, left + right)

            return 1 + max(left, right)

        dfs(root)
        return diameter

s = Solution()

assert s.tree_diameter(None) == 0
assert s.tree_diameter(TreeNode(2)) == 0
assert s.tree_diameter(TreeNode(1, TreeNode(2))) == 1
assert s.tree_diameter(TreeNode(1, TreeNode(2), TreeNode(3))) == 2
assert s.tree_diameter(TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))) == 3
assert s.tree_diameter(TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(6), TreeNode(7, TreeNode(8))), TreeNode(4)))) == 4
print("all tests passed")