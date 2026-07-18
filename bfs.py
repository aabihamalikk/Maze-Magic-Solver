from collections import deque

def solve(grid, start, goal):
    queue = deque([start]) 
    visited = {start}
    parent = {}
    nodes_explored = 0
  
    rows = len(grid)
    cols = len(grid[0])
    
    while queue:
        # Pop from the left (front) of the queue
        current = queue.popleft() 
        nodes_explored += 1
        
        if current == goal:
            return parent, nodes_explored
            
        r, c = current
       
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            
            # Check boundaries and make sure it's not a wall
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
                if (nr, nc) not in visited:
                    visited.add((nr, nc))
                    parent[(nr, nc)] = current
                    queue.append((nr, nc)) 
                    
    return None, nodes_explored