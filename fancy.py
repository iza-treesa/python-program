n = input("Enter a number: ")

inc = True
dec = True

for i in range(len(n) - 1):
    if int(n[i + 1])!=int(n[i])+1:
        inc = False
    if int(n[i])!=int(n[i + 1])-1:
        dec = False

if inc or dec:
    print("Fancy Number")
else:
    print("Not a Fancy Number")