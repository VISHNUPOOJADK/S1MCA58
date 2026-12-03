list1 = []
n = int(input("Enter the number of elements: "))
for i in range(n):
    num = int(input("Enter an element: "))
    list1.append(num)
total = sum(list1)
print("List:", list1)
print("Sum of all items:", total)
