n=int(input("enter no:"))
sqr=n*n
s=str(sqr)
mid=len(s)//2
le=int(s[:mid])
ri=int(s[mid:])
if le+ri==n:
    print("keprekar num")
else:
    print("not")

