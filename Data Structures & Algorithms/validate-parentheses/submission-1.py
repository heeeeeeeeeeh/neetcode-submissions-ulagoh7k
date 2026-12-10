class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        parenthesis = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for c in s:
            if c in parenthesis:
                if not stack or stack.pop() != parenthesis[c]:
                    return False
            else:
                stack.append(c)
        return not stack