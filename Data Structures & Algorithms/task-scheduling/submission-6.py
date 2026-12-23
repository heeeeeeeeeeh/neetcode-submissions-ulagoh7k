class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        maxCount = 0
        maxFreq = 0
        freq = defaultdict(int)
        for task in tasks:
            freq[task] += 1
            if freq[task] > maxFreq:
                maxCount = 1
                maxFreq = freq[task]
            elif freq[task] == maxFreq:
                maxCount += 1
        time = (maxFreq-1)* (n + 1) + maxCount
        return max(time, len(tasks))