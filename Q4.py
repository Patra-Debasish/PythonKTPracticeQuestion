# Remove Duplicate Elements
# Given a list containing duplicate values, remove duplicates without changing the original order.

numbers = list(map(int, input("Enter your numbers: ").split()))

unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print("Original list:", numbers)
print("List after removing duplicates:", unique_numbers)