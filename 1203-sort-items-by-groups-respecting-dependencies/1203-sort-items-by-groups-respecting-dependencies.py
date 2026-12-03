from collections import defaultdict, deque
class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        for i in range(n):
            if group[i]==-1:
                group[i]=m
                m+=1
        item_graph=defaultdict(list)
        group_graph=defaultdict(list)
        item_indegree=[0]*n
        group_indegree=[0]*m
        for i in range(n):
            for j in beforeItems[i]:
                item_graph[j].append(i)
                item_indegree[i]+=1
                if group[i]!=group[j]:
                    group_graph[group[j]].append(group[i])
                    group_indegree[group[i]]+=1
        def topo(graph,indegree,size):
            q=deque(i for i in range(size) if indegree[i]==0)
            order=[]
            while q:
                node=q.popleft()
                order.append(node)
                for nei in graph[node]:
                    indegree[nei]-=1
                    if indegree[nei]==0:
                        q.append(nei)
            return order if len(order)==size else []
        group_order=topo(group_graph,group_indegree,m)
        item_order=topo(item_graph,item_indegree,n)
        if not group_order or not item_order:
            return []
        grouped=defaultdict(list)
        for item in item_order:
            grouped[group[item]].append(item)
        ans=[]
        for g in group_order:
            ans.extend(grouped[g])
        return ans