class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        while asteroids:
            if asteroids[-1] < 0:
                stack.append(asteroids.pop())
                continue
            current = asteroids.pop()
            while stack and stack[-1] < 0 and current > 0:
                if current > -stack[-1]:
                    stack.pop()
                    continue
                if current == -stack[-1]:
                    stack.pop()
                break
            else:
                stack.append(current)

        return stack[::-1]


