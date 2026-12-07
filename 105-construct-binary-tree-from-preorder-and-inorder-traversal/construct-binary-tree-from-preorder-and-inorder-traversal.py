# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder, inorder):

        # Har value ka inorder index store karo
        inorder_map = {}

        for i in range(len(inorder)):
            inorder_map[inorder[i]] = i

        pre_index = 0

        def build(in_start, in_end):
            nonlocal pre_index

            if in_start > in_end:
                return None

            # Preorder se root lo
            root_val = preorder[pre_index]
            pre_index += 1

            root = TreeNode(root_val)

            # Root ki position directly find karo
            mid = inorder_map[root_val]

            # Pehle left subtree banao
            root.left = build(in_start, mid - 1)

            # Phir right subtree banao
            root.right = build(mid + 1, in_end)

            return root

        return build(0, len(inorder) - 1)

        