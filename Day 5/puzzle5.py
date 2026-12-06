import re

def append(current_num: int, input_num: str) -> int:
    return int(str(current_num) + input_num) if current_num else int(current_num)

def multiply(current_num: int, input_num: int) -> int:
    return current_num * input_num

def divide(current_num: int, input_num: int) -> int:
    return current_num // input_num

def change_digits(current_num: int, input_new_digit: str, input_old_digit: str) -> int:
    return int(str(current_num).replace(input_old_digit, input_new_digit))

def to_octal(current_num: int) -> int:
    return int(oct(current_num)[2:])

def backspace(current_num: int) -> int:
    return current_num // 10

def press(current_num: int, button: str):
    button = button.strip()
    if button == 'oct':
        return to_octal(current_num)
    elif button == 'bksp':
        return backspace(current_num)
    elif '->' in button:
        old, new = button.split('->')
        return change_digits(current_num, old, new)
    elif button[0] == '*':
        return multiply(current_num, int(button[1:]))
    elif button[0] == '/':
        return divide(current_num, int(button[1:]))
    else:
        return append(current_num, button)


def main(input_name: str, max_presses=3) -> int:
    with open(input_name) as f:
        microwave_buttons = re.findall(r'\[([^\]]+)\]', f.read())

    unique_numbers = {0}
    combination_numbers = {0}

    for _ in range(max_presses):
        combination_numbers = {press(n, b) for n in combination_numbers for b in microwave_buttons}
        unique_numbers = unique_numbers | combination_numbers

    return sum(unique_numbers)

print(main("input_puzzle5.txt"))
