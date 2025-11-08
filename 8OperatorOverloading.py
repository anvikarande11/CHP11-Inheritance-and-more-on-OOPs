class Programmer:
    def __init__(self,n):
        self.n=n
    def __add__(self,num):
        return self.n + num.n
    
    def __sub__(self,num):
        return self.n - num.n
    
    def __mul__(self,num):
        return self.n * num.n
    
    def __truediv__(self,num):
        return self.n / num.n
    
    def __floordiv__(self,num):
        return self.n / num.n
    
    
        
a=Programmer(12)
b=Programmer(3)

print(a+b)
print(a-b)
print(a * b)
print(a / b)
print(a / b)


