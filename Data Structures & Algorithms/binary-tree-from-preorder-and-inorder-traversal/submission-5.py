# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inIdx = preIdx = 0 
        def dfs(limit):
            nonlocal inIdx, preIdx
            # end of Tree
            if preIdx == len(preorder):
                return None
            # end of left/right subtree
            if inorder[inIdx] == limit:
                inIdx += 1
                return None
            # create nodes pre order
            node = TreeNode(preorder[preIdx])
            preIdx += 1
            node.left = dfs(node.val)
            node.right = dfs(limit)
            return node
        return dfs(float("inf"))                 