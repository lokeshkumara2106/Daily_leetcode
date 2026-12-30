class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        stack=[]
        duplicates=set()
        for c in arr:
            if c in duplicates:
                continue 
            if c in stack:
                stack.remove(c)
                duplicates.add(c)
            else:
                stack.append(c)
        print(stack)
        return stack[k-1] if len(stack)>=k else ""