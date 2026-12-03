from collections import defaultdict, deque
class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Give every ungrouped item its own group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Graphs and indegrees
        groupGraph = defaultdict(list)
        itemGraph = defaultdict(list)

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        # Build graphs
        for i in range(n):
            for prev in beforeItems[i]:

                # Same group: item dependency only
                if group[prev] == group[i]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1

                # Different groups: both dependencies
                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological sort helper
        def topoSort(graph, indegree, size):
            q = deque()

            for i in range(size):
                if indegree[i] == 0:
                    q.append(i)

            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            return order if len(order) == size else []

        # Sort groups
        groupOrder = topoSort(
            groupGraph, groupIndegree, m
        )

        if not groupOrder:
            return []

        # Sort items
        itemOrder = topoSort(
            itemGraph, itemIndegree, n
        )

        if not itemOrder:
            return []

        # Collect items belonging to each group
        groupItems = defaultdict(list)

        for item in itemOrder:
            groupItems[group[item]].append(item)

        # Construct final answer
        result = []

        for g in groupOrder:
            result.extend(groupItems[g])

        return result
