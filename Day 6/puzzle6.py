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
num_outer_layers = 1


while len(current_layers) > 1:
    current_layers -= set(outer_layer)
    next_outer_layer = set()

    for i in outer_layer:
        for j in grid_connections[i]:
            if j in current_layers:
                degrees[j] -=1
                next_outer_layer.add(j)

    outer_layer = [k for k in next_outer_layer if degrees[k] < 4]
    num_outer_layers += 1


print(num_outer_layers)
print(current_layers)

row = [corners[0], grid_connections[corners[0]][0]]
while len(grid_connections[row[-1]]) != 2:
    row.append(next(w for w in grid_connections[row[-1]] if w != row[-2] and len(grid_connections[w]) < 4))

rows = [row]
placed = set(row)
while len(placed) < len(grid_connections):
    next_row = [next(w for w in grid_connections[u] if w not in placed)
                for u in rows[-1]]
    placed.update(next_row)
    rows.append(next_row)

local = {node: (c, r) for r, nodes in enumerate(rows) for c, node in enumerate(nodes)}
anchors = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}

orientations = [(-1, 0, 0, -1), (-1, 0, 0, 1), (0, -1, -1, 0), (0, -1, 1, 0), (0, 1, -1, 0),
                (0, 1, 1, 0), (1, 0, 0, -1), (1, 0, 0, 1)]


def rotate(p, mat):
    a, b, c, d = mat
    return a * p[0] + b * p[1], c * p[0] + d * p[1]

def place(node):
    x, y = rotate(local[node], m)
    return x + shift[0], y + shift[1]

solution = None
for m in orientations:
    rx, ry = rotate(local['1'], m)
    shift = (anchors['1'][0] - rx, anchors['1'][1] - ry)

    if all(place(k) == target for k, target in anchors.items()):
        solution = place
        break

a, b = solution('2026')
print(f"{a},{b}")

