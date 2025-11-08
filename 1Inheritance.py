class Employee:
    Company="ITC"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}.")


# class programmer:
#     Company="ITC Infotech"
#     def show(self):
#         print(f"The name is {self.name} and the salary is {self.salary}")

#     def showlanguage(self):
#         print(f"The name is {self.name} and he is good with {self.language} language")

class programmer(Employee):
    Company="ITC Infotech"
    def showlanguage(self):
        print(f"The name is {self.name} and the salary is {self.salary}")
a=Employee()
b=programmer()

print(a.Company,b.Company)



