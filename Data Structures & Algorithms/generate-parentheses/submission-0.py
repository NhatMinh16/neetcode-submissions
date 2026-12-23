class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def backtrack(subset, open_brackets, close_brackets):
            if open_brackets == close_brackets == n:
                res.append("".join(subset))
                return
            if open_brackets < n:
                subset.append('(')
                open_brackets += 1
                backtrack(subset, open_brackets, close_brackets)
                subset.pop()
                open_brackets -= 1
            if close_brackets < open_brackets:
                subset.append(')')
                close_brackets += 1
                backtrack(subset, open_brackets, close_brackets)
                subset.pop()
                close_brackets -= 1
        backtrack([], 0, 0)
        return res
