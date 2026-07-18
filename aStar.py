def astar(grid, start, goal):
    n_rows = len(grid)
    n_cols = len(grid[0])
    si, sj = start
    ei, ej = goal

    # Heuristic table (Manhattan distance) —  same logic
    heuristic = []
    for i in range(n_rows):
        row = []
        for j in range(n_cols):
            if grid[i][j] == '#':      # 'X' = '#'
                row.append('#')
            else:
                row.append(abs(i - ei) + abs(j - ej))
        heuristic.append(row)

    # open_list stores: (f, g, row, col) —  same logic
    open_list = []
    open_list.append((heuristic[si][sj], 0, si, sj))

    g_cost    = {start: 0}
    came_from = {}
    closed_set = set()

    directions = [(1,0), (0,1), (-1,0), (0,-1)]

    found = False

    while open_list:
      
        min_index = 0
        for k in range(1, len(open_list)):
            if open_list[k][0] < open_list[min_index][0]:
                min_index = k

        f, g, ci, cj = open_list.pop(min_index)

        if (ci, cj) in closed_set:
            continue
        closed_set.add((ci, cj))

        if (ci, cj) == goal:
            found = True
            break

        for di, dj in directions:
            ni, nj = ci + di, cj + dj
            if not (0 <= ni < n_rows and 0 <= nj < n_cols):
                continue
            if grid[ni][nj] == '#':    # 'X' ='#'
                continue
            if (ni, nj) in closed_set:
                continue
            new_g = g + 1
            if (ni, nj) not in g_cost or new_g < g_cost[(ni, nj)]:
                g_cost[(ni, nj)]    = new_g
                came_from[(ni, nj)] = (ci, cj)
                new_f = new_g + heuristic[ni][nj]
                open_list.append((new_f, new_g, ni, nj))

    if found:
        path = []
        node = goal
        while node != start:
            path.append(node)
            node = came_from[node]
        path.append(start)
        path.reverse()
        return path, g_cost[goal], len(closed_set)

    return None, 0, len(closed_set)