INPUT_NAMES_PATH = "./input/names/invited_names.txt"
INPUT_LETTER_PATH = "./input/letters_to_send/starting_letter.txt"
OUTPUT_DIR_PATH = "./output/ready_to_send"
OUTPUT_FILE_NAME = "Letter_For_NAME.txt"

with open(INPUT_LETTER_PATH) as letter_file:
    letter_contents = letter_file.read()

with open(INPUT_NAMES_PATH) as names_file:
    names_content = names_file.read()

for name in names_content.splitlines():
    output_text = letter_contents[:] # deep copy
    output_text = output_text.replace("NAME", name)
    output_file_path = f"{OUTPUT_DIR_PATH}/{OUTPUT_FILE_NAME.replace('NAME', name)}"
    with open(output_file_path, mode="w") as output_file:
        output_file.write(output_text)