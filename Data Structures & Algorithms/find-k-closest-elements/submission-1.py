class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l = 0
        r = len(arr) - 1
        mid = 0
        while l < r:
            mid = (l + r) // 2
            if arr[mid] < x:
                l = mid + 1
            else:
                r = mid


        left = l - 1
        right = l
        while r - l - 1 < k:
            if l < 0:
                r += 1
            elif r >= len(arr):
                l -= 1
            else:
                if x - arr[l] <= arr[r] - x:
                    l -= 1
                else:
                    r += 1
        return arr[l+1:r]
        