
class Solution:
    def secondHighest(self, s: str) -> int:
        first = Second = -1
        for c in s:
            if c.isdigit():
                num = int(c)
                if num > first:
                    if num != first:
                        Second = first
                    first = num
                elif num < first and num > Second:
                    Second = num
        return Second