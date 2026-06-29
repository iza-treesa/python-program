price=200
student=int(input("student or not: "))
tick=int(input("number of tickets:"))
amount=price*tick
if student==1:
    amount=amount-(amount*5/100)
if tick>=15:
    amount=amount-(amount*20/100)
#if student==1 and tick>=15:
#    amount=amount-(amount*25/100)
print("total amount",amount)
