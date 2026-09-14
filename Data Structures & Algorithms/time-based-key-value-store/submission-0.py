class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:    #if key does not exist, create an empty list for its history
            self.store[key] = []

        self.store[key].append((timestamp, value))     #append the value and ts


    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:               #if the key is new its value wil be returned as empty string
            return ""

        values = self.store[key]        #gives history of the key after get is called

        left = 0                        #binary search ka setup
        right = len(values) - 1

        result = ""

        while left <= right:
            mid = (left + right) // 2

            if values[mid][0] <= timestamp:
                result = values[mid][1]
                left = mid + 1
            else:
                right = mid - 1

        return result
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)