class Employee:
    Company="ITC"
    Salary=1200
    def show(self):
        print(f"The name is {self.Company} and the salary is {self.Salary}.")

class Coder:
    Language="python"
    def printLanguages(self):
        print(f"Out of all the languages here is your language: {self.Language}")


class programmer(Employee,Coder):
    Company="ITC Infotech"
    def showlanguage(self):
        print(f"The name is {self.Company} and he is good with  {self.Language} language")

a=Employee()
b=programmer()

a.show()
b.show()
b.printLanguages()
b.showlanguage()





