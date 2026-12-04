class FreqStack:

    def __init__(self):
        self.stack = {}
        self.count = {}
        self.maxCount = 0
    def push(self, val: int) -> None:
        cnt = 1 + self.count.get(val, 0)
        self.count[val] = cnt
        if cnt > self.maxCount:
            self.maxCount = cnt
            self.stack[cnt] = []
        self.stack[cnt].append(val)

    def pop(self) -> int:
        res = self.stack[self.maxCount].pop()
        self.count[res] -= 1
        if not self.stack[self.maxCount]:
            self.maxCount -= 1
        return res


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()