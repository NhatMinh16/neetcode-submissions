class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        lookup = {
            '2': ['a', 'b', 'c'],
            '3': ['d', 'e', 'f'],
            '4': ['g', 'h', 'i'],
            '5': ['j', 'k', 'l'],
            '6': ['m', 'n', 'o'],
            '7': ['p', 'q', 'r', 's'],
            '8': ['t', 'u', 'v'],
            '9': ['w', 'x', 'y', 'z']
        }
        res = []

        def backtrack(index, subset):
            if len(subset) == len(digits):
                res.append("".join(subset))
                return
            for word in lookup[digits[index]]:
                subset.append(word)
                backtrack(index + 1, subset)
                subset.pop()
        backtrack(0, [])
        return res

