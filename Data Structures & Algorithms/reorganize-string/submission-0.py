class Solution:
    def reorganizeString(self, s: str) -> str:
        freq = {}
        for char in s:
            freq[char] = freq.get(char, 0) - 1
        maxHeap = []
        for key, value in freq.items():
            heapq.heappush(maxHeap, [value, key])
        if -maxHeap[0][0] > (len(s) + 1) // 2:
            return ''
        res = ''
        prev = None
        while maxHeap:
            cnt, char = heapq.heappop(maxHeap)
            res += char
            cnt += 1
            if prev:
                heapq.heappush(maxHeap, prev)
                prev = None
            if cnt != 0:
                prev = [cnt, char]
        if prev:
            return ""
        return res
