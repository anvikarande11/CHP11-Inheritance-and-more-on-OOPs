class Number:
    def __init__(self,n):
        self.n=n

    def __add__(self, num):
        return self.n + num.n
    def __sub__(self,num):
        return self.n - num.n

n=Number(1)
m=Number(2)

print(n+m)
print(n-m)

class Programmer:
    def __init__(self,n):
        self.n=n
    def __add__(self,num):
        return self.n + num.n
    
    def __sub__(self,num):
        return self.n - num.n
a=Programmer(3)
b=Programmer(4)

print(a+b)
print(a-b)






    
