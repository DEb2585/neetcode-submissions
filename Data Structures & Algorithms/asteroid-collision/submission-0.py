class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for a in asteroids:
            alive = True
            while alive and stack and stack[-1] > 0 and a < 0:
                if stack[-1] < -a:        # top smaller: it explodes, keep fighting
                    stack.pop()
                elif stack[-1] == -a:     # same size: both explode
                    stack.pop()
                    alive = False
                else:                     # top bigger: new one explodes
                    alive = False
            if alive:
                stack.append(a)
        return stack