num=list(map(int,input("enter values:").split()))
even=0
odd=0
for i in num:
    if i%2==0:
        even+=1
    else:
        odd+=1
print("even",even)
print("odd",odd)