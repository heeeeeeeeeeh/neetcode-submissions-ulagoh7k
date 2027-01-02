class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = []
        res = []
        def recurse(openN, closeN):
            if openN == closeN == n:
                res.append("".join(stack))
                return
            
            if openN < n:
                stack.append("(")
                recurse(openN + 1, closeN)
                stack.pop()
            if closeN < openN:
                stack.append(")")
                recurse(openN, closeN + 1)
                stack.pop()
        recurse(0, 0)
        return res