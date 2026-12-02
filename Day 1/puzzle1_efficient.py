import time

start = time.perf_counter()
with open("input_puzzle1.txt") as f:
    list_of_container_numbers = [int(line) for line in f if line.strip()]

max_list = max(list_of_container_numbers)

# Now, making a hash table with that size
hash_table = [0] * (max_list + 1)

for i in list_of_container_numbers:
    hash_table[i] += 1

sorted_list = sorted((i for i, c in enumerate(hash_table) if c), key=hash_table.__getitem__, reverse=True)
top3_numbers, bottom3_numbers = sorted_list[:3], sorted_list[-3:]
print(top3_numbers,"\n", [hash_table[i] for i in top3_numbers])
print(top3_numbers[0] * top3_numbers[1] * top3_numbers[2])
print(bottom3_numbers,"\n", [hash_table[i] for i in bottom3_numbers])
print(bottom3_numbers[0] * bottom3_numbers[1] * bottom3_numbers[2])

end = time.perf_counter()
print(f"Time: {(end-start)*1000:.3f}ms")
