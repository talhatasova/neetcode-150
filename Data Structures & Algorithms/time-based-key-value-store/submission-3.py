class TimeMap:

    def __init__(self):
        self.map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        new_val = self.map.get(key,[])
        new_val.append((value,timestamp))
        self.map[key] = new_val
    
    def get(self, key: str, timestamp: int) -> str:
        val = self.map.get(key, [])
        if not val:
            return ""
        
        L, R = 0, len(val)-1
        while L <= R:
            mid = L + (R-L)//2
            if val[mid][1] > timestamp:
                R = mid-1
            elif val[mid][1] < timestamp:
                L = mid+1
            else:
                return val[mid][0]

        return val[mid][0] if val[mid][1] < timestamp else val[mid-1][0] if mid > 0 and val[mid-1][1] < timestamp else ""