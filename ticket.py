tick=int(input("enter the number of tickets:"))
category=int(input("student or not:"))
price=200
total=0
discount=0

if category == 1:
    discount+=5
    print("Discount category:Student")

if tick>15:
    discount+=20
    print("Discount category:More than 15")

if discount>0:
    total =price*tick
    total=total*(1-(discount/100))
    print(total)
else:
    total=price*tick
    print(total)