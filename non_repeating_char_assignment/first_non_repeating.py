# Name: Justin Gcihure
# Email: justone.gichure@student.moringaschool.com
# Assignment: Find the First Non-Repeating Character

def first_non_repeating_char(s):
    counts = {}

    for char in s:
        counts[char.lower()] = counts.get(char.lower(), 0) + 1

    for char in s:
        if counts[char.lower()] == 1:
            return char

    return None

print(first_non_repeating_char("Hello"))   # Output: H
print(first_non_repeating_char("Swiss"))   # Output: w
print(first_non_repeating_char("aabbcc"))  # Output: None
