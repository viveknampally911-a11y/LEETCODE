from collections import deque

class Solution(object):
    def validPath(self, n, edges, source, destination):
        if source == destination:
            return True
            
        adj = {i: [] for i in range(n)}
        for s, d in edges:
            adj[s].append(d)
            adj[d].append(s)
            
        q = deque([source])
        visited = {source}
        
        while q:
            curr = q.popleft()
            if curr == destination:
                return True
            for nei in adj[curr]:
                if nei not in visited:
                    visited.add(nei)
                    q.append(nei)
                    
        return False
