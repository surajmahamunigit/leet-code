# 11.59

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def invert_tree(self, root: TreeNode|None) -> TreeNode|None:
        """Invert the given binary tree.

        Args:
            root: root node of the given binary tree
        Returns:
            TreeNode|None: inverted binary tree
        Time complexity: O(n) - n = total number of nodes in the tree
        Space complexity: O(h) - h = height of the tree
        """

        if root is None:
            return None

        root.left, root.right = root.right, root.left

        self.invert_tree(root.left)
        self.invert_tree(root.right)

        return root

s = Solution()

def tree_to_list(node):
    if node is None:
        return [None]
    return [node.val] + tree_to_list(node.left) + tree_to_list(node.right)

def check(root, expected):
    assert tree_to_list(s.invert_tree(root)) == tree_to_list(expected)

check(None, None)
check(TreeNode(1), TreeNode(1))
check(TreeNode(1, left=TreeNode(2)), TreeNode(1, right=TreeNode(2)))
check(TreeNode(1, right=TreeNode(2)), TreeNode(1, left=TreeNode(2)))

print("all tests passed")