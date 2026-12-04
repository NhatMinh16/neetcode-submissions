class Solution:
    def simplifyPath(self, path: str) -> str:
        file = path.split("/")
        stack = []
        for f in file:
            if f == "" or f == ".":
                continue
            if f == "..":
                if len(stack) > 0:
                    stack.pop()
                continue
            stack.append(f)
            
        return "/" + "/".join(stack)
            
