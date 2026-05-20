class Teacher:
    def __init__(self, fullname, salary):
        self.fullname = fullname
        self.__salary = salary

    @property
    def salary(self):
        return self.__salary


    @salary.setter
    def salary(self, new_salary):
        self.__salary = new_salary


t1 = Teacher('Karimov Aziz', 500)

res = t1.salary
print(res)

t1.salary = 700
print(t1.salary)
