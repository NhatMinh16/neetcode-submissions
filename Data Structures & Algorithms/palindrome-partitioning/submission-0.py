class Solution:
    def isPalindrome(self, string):
        l, r = 0, len(string) - 1
        while l < r:
            if string[l] != string[r]:
                return False
            l, r = l + 1, r - 1
        return True

    def partition(self, s: str) -> List[List[str]]:
        res = []

        def backtrack(subset, start, end):
            if start == len(s):
                res.append(subset.copy())
                return
            if end == len(s):
                return
            if self.isPalindrome(s[start:end+1]):
                subset.append(s[start:end+1])
                backtrack(subset, end + 1, end + 1)
                subset.pop()
            backtrack(subset, start, end + 1)
        backtrack([], 0, 0)
        return res
            