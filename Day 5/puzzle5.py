def append(current_num: int, input_num: int) -> int:
    return current_num*10 + input_num

def multiply(current_num: int, input_num: int) -> int:
    return current_num * input_num

def divide(current_num: int, input_num: int) -> int:
    return int(current_num / input_num)

def change_digits(current_num: int, input_new_digit: int, input_old_digit: int) -> int:
    str_num = str(current_num)
    for i, c in enumerate(str_num):
        if c == str(input_old_digit):
            str_num[i] = str(input_new_digit)

    return int(str_num)

def to_octal(current_num: int) -> int:
    return oct(current_num)[2:]

def backspace(current_num: int) -> int:
    return divide(current_num, 10)
