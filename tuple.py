tuple_list=eval(input("enter the list of tuple"))
k=int(input("enter column index k: "))
product=1
for tup in tuple_list:
    product=product*tup[k]
print(f"product of values:{k}:{product}")