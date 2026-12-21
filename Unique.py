#Problem Statement:
#Given a string, find the first character that appears only once.
#Input:
#text = "aabbcdeeff"
#Expected Output:
#c

def first_unique_character(text):
    char_count = {}

    for char in text:
        char_count[char] = char_count.get(char, 0) + 1

    for char in text:
        if char_count[char] == 1:
            return char

    return None

text = "aabbcdeeff"
result = first_unique_character(text)
print("First unique character:", result)