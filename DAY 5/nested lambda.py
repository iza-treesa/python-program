mul=lambda x:lambda y:x*y#lambda inside the lambda
double=mul(2)
print(double(10))