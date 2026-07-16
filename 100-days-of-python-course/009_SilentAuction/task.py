programming_dictionary = {
    "bug": "An error in a program that prevents the program from running as expected.",
    "Function": "A piece of code that you can easily call over and over again"
}

print(programming_dictionary["bug"])

programming_dictionary["Loop"] = "the action of doing something over and over"

for key in programming_dictionary:
    print(f"{key}:{programming_dictionary[key]}")


empty_dictionary = {}

empty_dictionary["Hello"] = "world"

#editing a value
empty_dictionary["Hello"] = "Everybody!"

# wiping a dictionary
empty_dictionary = {}