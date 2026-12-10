with open("input_puzzle8.txt") as f:
    instructions = f.read().splitlines()

seed = instructions[0].split('Seed: ')[1]
password_start = int(instructions[1].split('Password start: ')[1])
password_length = int(instructions[2].split('Password length: ')[1])

current_length = len(seed) + 1
n = 2
seed = seed + seed[0]

while current_length < password_start + password_length:
    seed = seed + seed[2*n-2:n-2:-1]
    current_length += n
    n += 1

print(seed[password_start-1:password_start+password_length-1:1])