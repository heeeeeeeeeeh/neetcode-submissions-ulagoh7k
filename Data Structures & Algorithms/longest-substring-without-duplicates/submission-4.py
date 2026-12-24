class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = len(set(s))
        if window == 1:
            return 1

        while window > 1:
            posible = -1
            for i in range(0, len(s)-window+1):
                sub_unique = len(set(s[i:i+window]))

                if window == sub_unique:  # Found
                    return window

                if sub_unique > posible:  # New posible window size
                    posible = sub_unique
            window = posible
        return 0
                    
