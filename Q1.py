
# 1.Find the Second Largest Number
# Write a Python program to find the second-largest number in a list without using the sort() function.

numbers = [10, 20, 30, 5, 25]

largest = float('-inf')
second_largest = float('-inf')

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num

    elif num > second_largest and num != largest:
        second_largest = num

if second_largest == float('-inf'):
    print("Second largest number does not exist")
else:
    print("Second largest number:", second_largest)