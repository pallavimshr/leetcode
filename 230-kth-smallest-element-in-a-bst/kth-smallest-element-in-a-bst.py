# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root, k):
        stack = []
        count = 0

        while root or stack:

            # Step 1: Leftmost node tak jao
            while root:
                stack.append(root)
                root = root.left

            # Step 2: Stack se node nikalo
            root = stack.pop()
            count += 1

            # Step 3: K-th smallest mil gaya
            if count == k:
                return root.val

            # Step 4: Right subtree explore karo
            root = root.right
