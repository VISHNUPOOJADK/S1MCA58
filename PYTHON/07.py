str1 = input("Enter a string: ")
first = str1[0]
result = first + str1[1:].replace(first, "$")
print("Modified string:", result)
