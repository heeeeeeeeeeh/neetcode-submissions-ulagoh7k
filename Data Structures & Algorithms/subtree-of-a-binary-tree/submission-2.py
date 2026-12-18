# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:  
 
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def serialize(node):
            if not node:
                return "$#"
            
            return "$" + str(node.val) + serialize(node.left)  + serialize(node.right)
        
        def z_func(s):
            l = r = 0
            z = [0] * len(s)
            for i in range(1, len(s)):
                if i <= r:
                    z[i] = min(z[i-l], r-i + 1)
                
                while i + z[i] < len(s) and s[z[i]] == s[i + z[i]]:
                    z[i] += 1
                
                if i + z[i] -1 < r:
                    l = i
                    r = i + z[i]-1
            return z

        rootStr = serialize(root)
        subStr = serialize(subRoot)
        s = subStr + "|" + rootStr
        z = z_func(s)
        for i in range(len(subStr) +1,len(s)):
            if z[i] == len(subStr):
                return True
        return False