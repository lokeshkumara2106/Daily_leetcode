from collections import deque

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        initial = (1 << n) - 1

        q = deque([initial])

        for _ in range(presses):
            size = len(q)
            seen = set(q)

            for _ in range(size):
                b = q.popleft()

                # Button 1: Toggle all bulbs
                t = b
                for i in range(n):
                    t ^= (1 << i)
                q.append(t)

                # Button 2: Toggle even labels
                t = b
                for i in range(1, n, 2):
                    t ^= (1 << i)
                q.append(t)

                # Button 3: Toggle odd labels
                t = b
                for i in range(0, n, 2):
                    t ^= (1 << i)
                q.append(t)

                # Button 4: Toggle labels 3k + 1
                t = b
                for i in range(0, n, 3):
                    t ^= (1 << i)
                q.append(t)

            # Remove duplicate configurations
            q = deque(set(q))

        return len(q)