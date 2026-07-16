# file = open("my_file.txt")
# contents = file.read()
# print(contents)

# file.close()

with open("my_file.txt") as file:
    contents = file.read()
    print(contents)

with open("my_file.txt", mode="w") as file:

    file.write("new text.")

with open("my_file.txt", mode="a") as file:

    file.write("\n\n\nAppended Text.")

# files in write mode will be created automatically
with open("new_file.txt", mode="w") as file:
    file.write("Python made this file.")