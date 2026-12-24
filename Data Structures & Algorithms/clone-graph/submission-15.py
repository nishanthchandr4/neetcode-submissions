"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        clones = {}
        def dfs(cur):
            clones[cur] = Node(cur.val)
            for neighbor in cur.neighbors:
                if neighbor not in clones:
                    dfs(neighbor)
                clones[cur].neighbors.append(clones[neighbor])
        
        dfs(node)
        return clones[node]
