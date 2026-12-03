list1 = []

n = int(input("Enter number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    list1.append(num)

print("Original List:", list1)

for i in range(n):
    if list1[i] > 100:
        list1[i] = "over"

print("Updated List:", list1)
