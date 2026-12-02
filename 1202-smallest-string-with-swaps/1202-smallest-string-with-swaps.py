class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px != py:
                parent[px] = py

        # Connect indices that can be swapped
        for x, y in pairs:
            union(x, y)

        # Group characters by connected component
        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(s[i])

        # Sort characters in each component
        for root in groups:
            groups[root].sort(reverse=True)

        # Build the smallest lexicographical string
        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return ''.join(result)