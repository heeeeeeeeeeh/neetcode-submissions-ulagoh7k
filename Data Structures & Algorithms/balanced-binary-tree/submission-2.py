# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node):
            if not node:
                return True, 0
            
            leftBal, leftH = dfs(node.left)
            rightBal, rightH = dfs(node.right)

            nodeBal = leftBal and rightBal and abs(leftH-rightH)<=1
            return (nodeBal, 1 + max(leftH, rightH))
        return dfs(root)[0]