import time

start = time.perf_counter()
with open("input_puzzle4.txt") as f:
    barcodes = f.read().strip().splitlines()

number_of_instructions = 0

for barcode in barcodes:
    for i in range(1, len(barcode)+1):
        correct_group = True

        for j in range(i):
            known_colors = set()

            for k in range(j, len(barcode), i):
                if barcode[k] != '?':
                    known_colors.add(barcode[k])

            if len(known_colors) > 1:
                correct_group = False
                break

        if correct_group:
            number_of_instructions += i
            break

giant_barcode = "".join(barcodes)
number_of_instructions_oneline = 0

for i in range(1, len(giant_barcode)+1):
    correct_group = True

    for j in range(i):
        known_colors = set()

        for k in range(j, len(giant_barcode), i):
            if giant_barcode[k] != '?':
                known_colors.add(giant_barcode[k])

        if len(known_colors) > 1:
            correct_group = False
            break

    if correct_group:
        number_of_instructions_oneline += i
        break

print(number_of_instructions)
print(number_of_instructions_oneline)
print(f"Time taken: {(time.perf_counter() - start) * 1000:.3f}ms")