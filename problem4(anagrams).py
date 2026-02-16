str1 = input("Enter first string:").lower()# Convert both strings to lowercase to ensure the comparison is case-insensitive
str2 = input("Enter second string:").lower()
if sorted(str1) == sorted(str2):
    print("The strings are anagrams.")
else:
    print("The strings are not anagrams.")