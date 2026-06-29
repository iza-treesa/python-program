#method of over loading
#-function with same name inside same class

class demo:
    #def add(self,a):
     #   print(a)
    #def add(self,a,b):
     #   print(a+b)
    def add(self,*number):
        print(sum(number))
obj=demo()
obj.add(8.9,9,0)
obj.add(10)
obj.add(10,20)
        