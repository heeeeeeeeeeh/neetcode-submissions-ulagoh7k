class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = Counter(tasks)
        maxFreq = max(freq.values())
        maxCount = sum([1 for freq in freq.values() if freq == maxFreq])
        time = (maxFreq-1)* (n + 1) + maxCount
        return max(time, len(tasks))