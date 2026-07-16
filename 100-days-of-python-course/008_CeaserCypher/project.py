letters = [
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z'
]

def get_next_value(cur_value):
    index = letters.index(cur_value)

    if(index == len(letters) - 1 ):
        return letters[0]

    return letters[index + 1]

def get_prev_value(cur_value):
    index = letters.index(cur_value)

    if(index == 0):
        return letters[-1]
    
    return letters[index - 1]


def get_shifted_value(original_value, shift_amount):
    new_letter = original_value
    index = letters.index(original_value)
    if(shift_amount >= 0):
        while shift_amount > 0:
            new_letter = get_next_value(new_letter)
            shift_amount -= 1
    else:
        while shift_amount < 0:
            new_letter = get_prev_value(new_letter)
            shift_amount += 1
    
    return new_letter

encode_mode = "encode"
decode_mode = "decode"
valid_modes = [encode_mode, decode_mode]
should_quit = False

while not should_quit:
    mode = input("Type 'encode' to encrypt, type 'decode' to decrypt: ").lower()


    while mode not in valid_modes:
        print(f"Sorry, {mode} is not a valid selection.")
        mode = input("Please type 'encode' or 'decode': ")

    message = input("Type your message: \n").lower()
    shift_num = int(input("type the shift number: ").strip())

    if mode == decode_mode:
        shift_num = -shift_num

    new_message = ""
    for char in message:
        if(char not in letters):
            new_message += char
        else:
            new_message += get_shifted_value(char, shift_num)

    print(f"Here is the {mode}d result: {new_message}")

    exit_command = input("Type 'yes' if you want to go again, Otherwise type anything else: ").lower()
    if exit_command != "yes":
        should_quit = True

    
