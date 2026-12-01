import time

start = time.perf_counter()
with open("input_puzzle1.txt") as f:
    list_of_container_numbers = [int(line) for line in f if line.strip()]

max_list = max(list_of_container_numbers)

# Now, making a hash table with that size
hash_table = [0] * (max_list + 1)

for i in list_of_container_numbers:
    hash_table[i] += 1

top3_numbers = sorted(range(len(hash_table)), key=lambda i: hash_table[i], reverse=True)[:3]
print(top3_numbers,"\n", [hash_table[i] for i in top3_numbers])
print(top3_numbers[0] * top3_numbers[1] * top3_numbers[2])

end = time.perf_counter()
print(f"Time: {(end-start)*1000:.3f}ms")