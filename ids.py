def print_grid(grid):
    for row in grid:
        print(' '.join(row))


def get_neighbors(grid, node):
    rows = len(grid)
    cols = len(grid[0])
    r, c = node
    neighbors = []
    directions = [(-1,0), (1,0), (0,-1), (0,1)]
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#':
            neighbors.append((nr, nc))
    return neighbors


def dls(grid, start, goal, depth_limit):
    stack = [(start, [start], 0, 0)]
    nodes_explored = 0
    while stack:
        node, path, cost, depth = stack.pop()
        nodes_explored += 1
        if node == goal:
            return path, cost, nodes_explored
        if depth < depth_limit:
            for neighbor in get_neighbors(grid, node):
                if neighbor not in path:
                    stack.append((neighbor, path + [neighbor], cost + 1, depth + 1))
    return None, 0, nodes_explored


def ids(grid, start, goal):
    total_nodes = 0
    max_depth = len(grid) * len(grid[0])
    for depth_limit in range(max_depth + 1):
        path, cost, nodes = dls(grid, start, goal, depth_limit)
        total_nodes += nodes
        if path is not None:
            return path, cost, total_nodes, depth_limit
    return None, 0, total_nodes, -1


def print_grid_with_path(grid, path, marker='*'):
    for r in range(len(grid)):
        row_display = []
        for c in range(len(grid[0])):
            if (r, c) == path[0]:
                row_display.append('S')
            elif (r, c) == path[-1]:
                row_display.append('G')
            elif (r, c) in path:
                row_display.append(marker)
            else:
                row_display.append(grid[r][c])
        print(' '.join(row_display))