# 7.22

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def balanced_tree(self, root: TreeNode|None) -> bool:
        """Find out if the given binary tree is balanced or not.

        Args:
            root: root node of the given binary tree
        Returns:
            bool: True if tree is balanced, else False
        Time complexity: O(n) - n = number of nodes in the tree
        Space complexity: O(h) - h = height of the tree
        """

        def dfs(node):

            if not node:
                return [True, 0]    # [is_balanced, height]

            left = dfs(node.left)
            right = dfs(node.right)

            is_balanced = left[0] and right[0] and abs(left[1] - right[1]) <= 1

            return [is_balanced, 1 + max(left[1], right[1])]

        return dfs(root)