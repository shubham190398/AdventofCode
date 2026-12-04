import time

start = time.perf_counter()
with open("input_puzzle3.txt") as f:
    tree_map = []
    for line in f.readlines():
        tree_map.append(line.strip())

num_squares = 0
height, width = len(tree_map), len(tree_map[0])

for i in range(height):
    for j in range(width):
        if tree_map[i][j] != '#':
            continue
        else:
            for k in range(1, width-j):
                for l in range(0, min(j, height - i - k - 1) + 1):
                    if tree_map[i+l][j+k] == '#' and tree_map[i+k+l][j+k-l] == '#' and tree_map[i+k][j-l] == '#':
                        num_squares += 1


print(num_squares)
print(f"Time taken: {(time.perf_counter() - start) * 1000:.3f}ms")