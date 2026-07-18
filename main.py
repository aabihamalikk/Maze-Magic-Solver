from bfs import solve as bfs
from dfs import solve as dfs
from ids import ids, print_grid, print_grid_with_path
from aStar import astar

# ── GRID SIZE ─────────────────────────────────────
while True:
    try:
        rows = int(input("Enter rows: "))
        cols = int(input("Enter cols: "))
        if rows < 2 or cols < 2:
            print("Rows and cols must be at least 2!")
            continue
        break
    except ValueError:
        print("Numbers only!")

# ── BUILD GRID ────────────────────────────────────
grid = []
for r in range(rows):
    row = []
    for c in range(cols):
        row.append('.')
    grid.append(row)

print("\nGrid:")
print_grid(grid)

# ── WALLS ─────────────────────────────────────────
print("\nEnter walls (row col), type 'done' when finished:")
while True:
    wall = input("Wall: ")
    if wall.strip() == 'done':
        break
    parts = wall.split()
    if len(parts) != 2:
        print("Invalid! Enter: row col (e.g. 1 2)")
        continue
    try:
        r, c = int(parts[0]), int(parts[1])
    except ValueError:
        print("Numbers only!")
        continue
    if 0 <= r < rows and 0 <= c < cols:
        grid[r][c] = '#'
    else:
        print(f"Invalid! Row 0-{rows-1} and Col 0-{cols-1} only")

print("\nMaze with walls:")
print_grid(grid)

# ── START ─────────────────────────────────────────
while True:
    try:
        s = input("\nStart position (row col): ").split()
        if len(s) != 2:
            print("Enter: row col (e.g. 0 0)")
            continue
        sr, sc = int(s[0]), int(s[1])
        if not (0 <= sr < rows and 0 <= sc < cols):
            print(f"Invalid! Row 0-{rows-1} and Col 0-{cols-1} only")
            continue
        if grid[sr][sc] == '#':
            print("Start cannot be on a wall!")
            continue
        start = (sr, sc)
        break
    except ValueError:
        print("Numbers only!")

# ── GOAL ──────────────────────────────────────────
while True:
    try:
        g = input("Goal position (row col): ").split()
        if len(g) != 2:
            print("Enter: row col (e.g. 4 4)")
            continue
        gr, gc = int(g[0]), int(g[1])
        if not (0 <= gr < rows and 0 <= gc < cols):
            print(f"Invalid! Row 0-{rows-1} and Col 0-{cols-1} only")
            continue
        if grid[gr][gc] == '#':
            print("Goal cannot be on a wall!")
            continue
        if (gr, gc) == start:
            print("Goal and Start cannot be the same!")
            continue
        goal = (gr, gc)
        break
    except ValueError:
        print("Numbers only!")

# ── RUN BFS ───────────────────────────────────────
print("\nRunning BFS")
bfs_parent, bfs_nodes = bfs(grid, start, goal)

print("\n---------- BFS Result ----------")
if bfs_parent is None:
    print_grid(grid)
    print("No path found! Goal is blocked.")
else:
    bfs_path = []
    node = goal
    while node != start:
        bfs_path.append(node)
        node = bfs_parent[node]
    bfs_path.append(start)
    bfs_path.reverse()

    print_grid_with_path(grid, bfs_path, marker='X')
    print("\nPath: ", end='')
    for i in range(len(bfs_path)):
        if i == len(bfs_path) - 1:
            print(bfs_path[i])
        else:
            print(bfs_path[i], end=' -> ')
    print(f"Cost: {len(bfs_path) - 1}")
    print(f"Nodes Explored: {bfs_nodes}")

# ── RUN DFS ───────────────────────────────────────
print("\nRunning DFS")
dfs_parent, dfs_nodes = dfs(grid, start, goal, rows)

print("\n---------- DFS Result ----------")
if dfs_parent is None:
    print_grid(grid)
    print("No path found! Goal is blocked.")
else:
    dfs_path = []
    node = goal
    while node != start:
        dfs_path.append(node)
        node = dfs_parent[node]
    dfs_path.append(start)
    dfs_path.reverse()

    print_grid_with_path(grid, dfs_path, marker='+')
    print("\nPath: ", end='')
    for i in range(len(dfs_path)):
        if i == len(dfs_path) - 1:
            print(dfs_path[i])
        else:
            print(dfs_path[i], end=' -> ')
    print(f"Cost: {len(dfs_path) - 1}")
    print(f"Nodes Explored: {dfs_nodes}")

# ── RUN IDS ───────────────────────────────────────
print("\nRunning IDS")
ids_path, ids_cost, ids_nodes, ids_depth = ids(grid, start, goal)

print("\n--------- IDS Result ---------")
if ids_path is None:
    print_grid(grid)
    print("No path found! Goal is blocked.")
else:
    print_grid_with_path(grid, ids_path)
    print("\nPath: ", end='')
    for i in range(len(ids_path)):
        if i == len(ids_path) - 1:
            print(ids_path[i])
        else:
            print(ids_path[i], end=' -> ')
    print(f"Cost: {ids_cost}")
    print(f"Nodes Explored: {ids_nodes}")
    print(f"Depth Found At: {ids_depth}")

# ── RUN A* ────────────────────────────────────────
print("\nRunning A*")
as_path, as_cost, as_nodes = astar(grid, start, goal)

print("\n--------- A* Result ---------")
if as_path is None:
    print_grid(grid)
    print("No path found! Goal is blocked.")
else:
    print_grid_with_path(grid, as_path, marker='o')
    print("\nPath: ", end='')
    for i in range(len(as_path)):
        if i == len(as_path) - 1:
            print(as_path[i])
        else:
            print(as_path[i], end=' -> ')
    print(f"Cost: {as_cost}")
    print(f"Nodes Explored: {as_nodes}")
