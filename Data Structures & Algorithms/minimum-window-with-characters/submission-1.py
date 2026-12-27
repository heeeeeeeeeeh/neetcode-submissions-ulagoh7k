class Solution:
    def minWindow(self, s: str, t: str) -> str:
        minL = float("inf")
        resStart = resEnd = 0

        countT = Counter(t)
        countS = defaultdict(int)
        need, have = len(countT), 0

        l = 0
        for r in range(len(s)):
            countS[s[r]] += 1

            if s[r] in countT and countS[s[r]] == countT[s[r]]:
                have += 1
            
            while have == need:
                if r-l + 1 < minL:
                    minL = r-l + 1
                    resStart, resEnd = l, r + 1
                countS[s[l]] -= 1
                if s[l] in countT and countS[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1
        return s[resStart: resEnd]