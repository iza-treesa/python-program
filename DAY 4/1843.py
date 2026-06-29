n=int(input("enter the number of items: "))
items=[]
for i in range(n):
    name = input("Enter product name: ")
    price = int(input("Enter price: "))
    items.append([name, price])

sortBy = input("Enter sort type (key/price): ")

if sortBy == "key":
    items.sort()
else:
    items.sort(key=lambda x: x[1])

print(items)