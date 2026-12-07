with open("input_puzzle6.txt") as f:
    grid_lines = f.read().splitlines()

grid_connections = {}

for grid_line in grid_lines:
    grid_key = grid_line.split('-')[0]
    grid_values = list(grid_line.split('-')[1].split(','))
    grid_connections.setdefault(grid_key, []).extend(grid_values)
    for i in grid_values:
        grid_connections.setdefault(i, []).append(grid_key)

corners = []
edges = []

for key, values in grid_connections.items():
    if len(values) == 2:
        corners.append(key)
    elif len(values) == 3:
        edges.append(key)


degrees = {k: len(v) for k,v in grid_connections.items()}
outer_layer = corners + edges
current_layers = set(grid_connections)

while len(current_layers) > 1:
    current_layers -= set(outer_layer)
    next_outer_layer = set()

    for i in outer_layer:
        for j in grid_connections[i]:
            if j in current_layers:
                degrees[j] -=1
                next_outer_layer.add(j)

    outer_layer = [k for k in next_outer_layer if degrees[k] < 4]

print(current_layers)