# Day 2: Python Functions, Loops, Lists & Strings

# 1. Count even numbers in a list
def count_even(numbers):
    count = 0
    for i in numbers:
        if i % 2 == 0:
            count += 1
    return count


# 2. Return a list of words with more than 4 letters
def get_long_words(words):
    result = []
    for i in words:
        if len(i) > 4:
            result.append(i)
    return result


# 3. Remove all vowels from a string
def remove_vowels(text):
    result = ""
    for i in text:
        if i not in "aeiou":
            result += i
    return result


# 4. Return a list of positive numbers (> 0)
def get_positive(numbers):
    result = []
    for i in numbers:
        if i > 0:
            result.append(i)
    return result


# 5. Replace spaces with underscores
def replace_spaces(text):
    result = ""
    for i in text:
        if i == " ":
            result += "_"
        else:
            result += i
    return result


# --- Test Runs ---
print(count_even([10, 15, 22, 33, 40]))                     # 3
print(get_long_words(["cat", "python", "sun", "coding", "data"]))  # ['python', 'coding']
print(remove_vowels("developer"))                           # dvlpr
print(get_positive([-5, 12, 0, 7, -3, 19]))                 # [12, 7, 19]
print(replace_spaces("hello world python"))                 # hello_world_python
