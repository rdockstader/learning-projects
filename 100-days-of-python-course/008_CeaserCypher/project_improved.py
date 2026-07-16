import string

letters = string.ascii_lowercase

def get_shifted_value(char, shift_amount):
    index = letters.index(char)
    return letters[(index + shift_amount) % len(letters)]

should_quit = False

while not should_quit:
    mode = input("Type 'encode' to encrypt, type 'decode' to decrypt: ").lower()
    while mode not in ("encode", "decode"):
        print(f"Sorry, '{mode}' is not valid.")
        mode = input("Please type 'encode' or 'decode': ")

    message = input("Type your message:\n").lower()
    shift_num = int(input("Type the shift number: ").strip())

    if mode == "decode":
        shift_num = -shift_num

    result = "".join(
        get_shifted_value(char, shift_num) if char in letters else char
        for char in message
    )

    print(f"Here is the {mode}d result: {result}")

    if input("Type 'yes' to go again, otherwise anything else: ").lower() != "yes":
        should_quit = True