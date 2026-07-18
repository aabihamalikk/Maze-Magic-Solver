def solve(maze, start, finish, size):
    stack = [start] 
    visited = {start}
    parent = {}
    nodes_explored = 0
    
    while stack:
        current = stack.pop() 
        nodes_explored += 1
        
        if current == finish:
            return parent, nodes_explored
            
        r, c = current
        # Look at neighbors
        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < size and 0 <= nc < size and maze[nr][nc] != "#":
                if (nr, nc) not in visited:
                    visited.add((nr, nc))
                    parent[(nr, nc)] = (current)
                    stack.append((nr, nc)) # Push onto the top of the stack
                    
    return None, nodes_explored