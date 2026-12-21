# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = float("-inf")
        def dfs(node):
            nonlocal res
            if not node:
                return 0
            
            leftMax = dfs(node.left)
            leftMax = max(0, leftMax)
            rightMax = dfs(node.right)
            rightMax = max(0, rightMax)

            res = max(res, leftMax + rightMax + node.val)
            return node.val + max(leftMax,rightMax)
        dfs(root)
        return res