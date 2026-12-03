class CyclicDependencyException(Exception):
    "Raised when there is a cyclic dependecy in graph"
    pass

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:

        # 1. Fill item to group mapping to create new groups for items non in any group
        def create_and_fill_groups():
            nonlocal m
            for i in range(n):
                if group[i] == -1:
                    group[i] = m
                    m += 1
            return m
        
        def get_items_in_group():
            nonlocal m
            items_in_group = [ [] for _ in range(m)]
            for i in range(n):
                items_in_group[group[i]].append(i)
            return items_in_group
        
        # 2. Create adjacency list from beforeItems[] also calculate indegree
        def get_adjacency_list_from_beforeItems():     
            nonlocal m, n
            group_indegree = [0] * m
            group_adj = [ set() for _ in range(m)]
            group_item_adj = []
            item_adj = [ [] for _ in range(n)]
            item_indegree = [0] * n

            for i in range(n):
                for beforeItem in beforeItems[i]:
                    if group[beforeItem] == group[i]:
                        item_adj[beforeItem].append(i)
                        item_indegree[i] += 1
                    else:
                        if group[i] not in group_adj[group[beforeItem]]:
                            group_adj[group[beforeItem]].add(group[i])
                            group_indegree[group[i]] += 1
            
            return item_adj, item_indegree, group_adj, group_indegree
                

        def get_topological_order_of_items_in_group(items: List[int]) -> List[int]:
            queue = []
            items_topological_order = []

            for i in items:
                if item_indegree[i] == 0:
                    queue.append(i)
            
            while len(queue):
                new_queue = []
                for item in queue:
                    items_topological_order.append(item)
                    for after_item in item_adj[item]:
                        item_indegree[after_item] -= 1
                        if item_indegree[after_item] == 0:
                            new_queue.append(after_item)
                queue = new_queue
            
            for item in items:
                if item_indegree[item] != 0:
                    raise CyclicDependencyException
            
            return items_topological_order

        # 3. Perform topological sorting based on groups
        def get_topological_order(items_in_group: List[List[int]]):
            nonlocal m
            queue = []
            for group_id in range(m):
                if group_indegree[group_id] == 0:
                    queue.append(group_id)

            topological_order = []
            while len(queue):
                new_queue = []
                for group_id in queue:
                    try:
                        # topological order of items with in group
                        items_topological_order = get_topological_order_of_items_in_group(items_in_group[group_id])
                    except CyclicDependencyException:
                        # fail fast and return empty list if items with in group have cyclic dependency
                        return []
                    topological_order.extend(items_topological_order)
                    for after_group_id in group_adj[group_id]:
                        group_indegree[after_group_id] -= 1
                        if group_indegree[after_group_id] == 0:
                            new_queue.append(after_group_id)
                queue = new_queue
            
            for group_id in range(m):
                if group_indegree[group_id] != 0:
                    # fail fast and return empty list if groups have cyclic dependency 
                    return []
            return topological_order

        create_and_fill_groups()
        item_adj, item_indegree, group_adj, group_indegree =  get_adjacency_list_from_beforeItems()
        items_in_group = get_items_in_group()

        return get_topological_order(items_in_group)
