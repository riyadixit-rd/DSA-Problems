from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # 1. Assign unique group IDs to ungrouped items (-1)
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1
        
        # 2. Initialize graphs and in-degree arrays for items and groups
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        
        group_graph = defaultdict(list)
        group_indegree = [0] * group_id
        
        for curr in range(n):
            for prev in beforeItems[curr]:
                # Item-level dependency
                item_graph[prev].append(curr)
                item_indegree[curr] += 1
                
                # Group-level dependency (only when items are in different groups)
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1
        
        # Helper function for Kahn's Algorithm (Topological Sort)
        def topological_sort(graph, indegree, total_nodes):
            queue = deque([node for node in range(total_nodes) if indegree[node] == 0])
            order = []
            while queue:
                curr = queue.popleft()
                order.append(curr)
                for nxt in graph[curr]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == total_nodes else []
        
        # 3. Topologically sort both items and groups
        item_order = topological_sort(item_graph, item_indegree, n)
        group_order = topological_sort(group_graph, group_indegree, group_id)
        
        # If either has a cycle, no valid ordering exists
        if not item_order or not group_order:
            return []
        
        # 4. Bucket sorted items into their respective groups
        grouped_items = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)
        
        # 5. Assemble final result following the sorted group order
        result = []
        for grp in group_order:
            result.extend(grouped_items[grp])
            
        return result