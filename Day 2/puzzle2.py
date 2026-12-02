import time

start = time.perf_counter()
with open("input_puzzle2.txt") as f:
    robot_program = f.read()

association_dict = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}

current_position = 1
distance_travelled = 0

for c in robot_program:
    final_position = association_dict[c]
    if final_position > current_position:
        distance_travelled = distance_travelled + (final_position - current_position)
        current_position = final_position
    else:
        distance_travelled = distance_travelled + (6 - current_position) + final_position
        current_position = final_position

print(f"Distance travelled: {distance_travelled}")
print(f"Time taken: {(time.perf_counter() - start)*1000:.3f}")