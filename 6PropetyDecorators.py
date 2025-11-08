class Employee:
    a=1
    @classmethod
    def show(cls):
        print(f"The class attribute of a is {cls.a}")
    
    @property
    def name(self):
        return f"{self.fname} {self.lname}"
    
    @name.setter
    def name(self,value):
        self.fname=value.split(" ")[0]
        self.lname=value.split(" ")[1]

  
    # @property
    # def name(self):
    #     return self.hname
    # @name.setter
    # def name(self,value):
    #     self.hname=value



e=Employee()
e.a=45

e.name="Anvi khan"
print(e.fname,e.lname,)

e.show()

# h=Employee()
# h.name="Harry"
# print(h.name)

# e.show()