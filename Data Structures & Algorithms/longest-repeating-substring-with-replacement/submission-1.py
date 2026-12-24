class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = r = 0
        win = defaultdict(int)
        maxL = 0
        maxFreq = 0

        for r in range(len(s)):
            win[s[r]] += 1
            maxFreq = max(maxFreq, win[s[r]])

            if r-l+1-maxFreq > k:
                win[s[l]] -= 1
                l += 1
            maxL = max(maxL, r-l+1)
        return maxL
