import time

start = time.perf_counter()
with open("input_puzzle2.txt") as f:
    robot_program = f.read().strip()

association_dict = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
number_of_characters = [0, 0, 0, 0, 0, 0]

for c in robot_program:
    number_of_characters[association_dict[c]-1] += 1

new_program = "r"*number_of_characters[0] + "v"*number_of_characters[5] + "b"*number_of_characters[4] + "g"*number_of_characters[3] + "y"*number_of_characters[2] + "o"*number_of_characters[1]

current_position = 1
distance_travelled = 0

for c in new_program:
    final_position = association_dict[c]
    if final_position > current_position:
        distance_travelled = distance_travelled + (final_position - current_position)
        current_position = final_position
    else:
        distance_travelled = distance_travelled + (6 - current_position) + final_position
        current_position = final_position

print(new_program)
print(f"Distance travelled: {distance_travelled}")
print(f"Time taken: {(time.perf_counter() - start)*1000:.3f}")