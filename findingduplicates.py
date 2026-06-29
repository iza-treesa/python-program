num=list(map(int,input("enter the values:").split()))
if len(num)==len(set(num)):
    print(False)
else:
    print(True)
