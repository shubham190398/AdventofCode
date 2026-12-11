from math import isqrt

with open("input_puzzle8.txt") as f:
    instructions = f.read().splitlines()

seed = instructions[0].split('Seed: ')[1]
password_start = int(instructions[1].split('Password start: ')[1]) + 100000000000000
password_length = int(instructions[2].split('Password length: ')[1])


def where_did_the_character_come_from(sent_seed, required_position):
    current_length = len(sent_seed)

    while required_position > current_length:
        n = (isqrt(8 * (required_position - current_length) + 1) - 1) // 2

        while current_length + n*(n+1)//2 < required_position:
            n += 1
        while n > 1 and current_length + n*(n-1)//2 >= required_position:
            n -= 1

        string_length = current_length + n*(n-1)//2
        required_position = 2*n - (required_position - string_length)

    return sent_seed[required_position - 1]

print(''.join(where_did_the_character_come_from(seed, password_start + i) for i in range(password_length)))