class Employee:
    a=1
    @classmethod
    def show(cls):
        print(f"The class attribute of a is {cls.a}")


# a=Employee()
# a.show()

e=Employee()
e.a=45
e.show()


class Programmer:
    b=23
    # @classmethod
    def give(self):
        print(f"The class attribute of the numberb of o.g google pr managers is {self.b}.")

h=Programmer()
h.b=34
h.give()

class Programmer:
    b=23
    @classmethod
    def give(cls):
        print(f"The class attribute of the numberb of o.g google pr managers is {cls.b}.")

h=Programmer()
h.b=34
h.give()