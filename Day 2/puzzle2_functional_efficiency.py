from collections import Counter
import time

start = time.perf_counter()
color_string = "roygbv"

def step(current, target):
    return (target - current - 1) % 6 + 1

def distance(program):
    current_pos = 0
    distance_travelled = 0

    for c in program:
        target_pos = color_string.index(c)
        distance_travelled += step(current_pos, target_pos)
        current_pos = target_pos

    return distance_travelled

def rearranged_distance(program):
    counts = Counter(program)
    current_pos = 0
    distance_travelled = 0

    for c in "rvbgyo":
        if counts[c]:
            target_pos = color_string.index(c)
            distance_travelled += step(current_pos, target_pos) + 6 * (counts[c] - 1)
            target_pos = current_pos

    return distance_travelled


with open("input_puzzle2.txt") as f:
    robot_program = f.read().strip()

print(f"Part 1 distance: {distance(robot_program)}")
print(f"Part 2 distance: {rearranged_distance(robot_program)}")
print(f"Time taken: {(time.perf_counter() - start)*1000:.3f}")