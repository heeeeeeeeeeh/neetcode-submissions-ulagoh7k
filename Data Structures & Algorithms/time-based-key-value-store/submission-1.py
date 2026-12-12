class TimeValue:
    def __init__(self, time, value):
        self.time = time
        self.value = value
class TimeMap:

    def __init__(self):
        self.map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.map[key].append(TimeValue(timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        values = self.map.get(key, None)
        res = ""
        if values:
            l, r = 0, len(values)-1
            while l <= r:
                mid = l + (r-l)//2
                if timestamp == values[mid].time:
                    return values[mid].value
                elif values[mid].time < timestamp:
                    res = values[mid].value
                    l = mid + 1
                else:
                    r = mid - 1
        return res
