# 2.Count Character Frequency
# Given a string, count how many times each character appears without using the Counter module.

text = "hello world"

frequency = {}

for char in text:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

print(frequency)