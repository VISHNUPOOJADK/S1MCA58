list1 = []
list2 = []

n1 = int(input("Enter number of elements in first list: "))

for i in range(n1):
    num = int(input("Enter element: "))
    list1.append(num)

n2 = int(input("Enter number of elements in second list: "))

for i in range(n2):
    num = int(input("Enter element: "))
    list2.append(num)

print("First List:", list1)
print("Second List:", list2)

if len(list1) == len(list2):
    print("Both lists have same length")
else:
    print("Lists have different length")

if sum(list1) == sum(list2):
    print("Both lists have same sum")
else:
    print("Lists have different sum")

if set(list1) & set(list2):
    print("Common values:", set(list1) & set(list2))
else:
    print("No common values")
