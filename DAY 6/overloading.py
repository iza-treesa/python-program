print(10+20)
print("hello guys")
print(5*4)
print("hi"*5)
#custom operator overloading
class book:
    def __init__(self,pages):
        self.pages=pages
    #magic method
    def __add__(self,other):
        return self.pages+other.pages
b1=book(200)
b2=book(300)
print(b1+b2)