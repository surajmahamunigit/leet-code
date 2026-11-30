# 7.37

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def is_balanced(self, root: TreeNode|None) -> bool:
        """Find out if the given tree is balanced or not.

        Args:
            root: root node of the given tree
        Returns:
            bool: True if the given tree is balanced else False
        Time complexity: O(n) - n = total number of nodes in the tree
        Space complexity: O(h) - h = height of the tree
        """

        def dfs(node: TreeNode|None) -> tuple[bool, int]:
            if node is None:
                return True, 0

            left_balanced, left_height = dfs(node.left)
            right_balanced, right_height = dfs(node.right)

            is_balanced = left_balanced and right_balanced and abs(left_height - right_height) <= 1

            return is_balanced, 1 + max(left_height, right_height)

        return dfs(root)[0]

s = Solution()

assert s.is_balanced(None) is True

assert s.is_balanced(TreeNode(1)) is True

assert s.is_balanced(TreeNode(1, TreeNode(2), TreeNode(3))) is True

assert s.is_balanced(TreeNode(1, TreeNode(2, TreeNode(3)))) is False