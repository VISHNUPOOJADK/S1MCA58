text = input("Enter a line of text: ")

words = text.split()

count = {}

for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

print("Word Occurrences:")
for word, n in count.items():
    print(word, ":", n)
