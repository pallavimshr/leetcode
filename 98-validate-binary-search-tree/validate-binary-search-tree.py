# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root):

        def dfs(node, minimum, maximum):
            if not node:
                return True

            # Current node allowed range mein hai ya nahi
            if node.val <= minimum or node.val >= maximum:
                return False

            # Left subtree: maximum limit current node banega
            left = dfs(node.left, minimum, node.val)

            # Right subtree: minimum limit current node banega
            right = dfs(node.right, node.val, maximum)

            return left and right

        return dfs(root, float('-inf'), float('inf'))

        