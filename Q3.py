# Check Anagram Strings
# Write a program to check whether two given strings are anagrams of each other.


str1 = str(input("Enter first string: "))
str2 = str(input("Enter second string: "))

if len(str1) != len(str2):
    print("Strings are not anagrams")

else:
    frequency = {}

    for char in str1:
        frequency[char] = frequency.get(char, 0) + 1

    for char in str2:
        if char in frequency:
            frequency[char] -= 1
        else:
            print("Strings are not anagrams")
            break

    else:
        if all(count == 0 for count in frequency.values()):
            print("Strings are anagrams")
        else:
            print("Strings are not anagrams")