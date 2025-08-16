class Employee: 
    def __init__(self, salary, name): 
        self.__salary = float(salary) # private attribute, cast to float 
        self._name = (name) 

    def display_info(self): 
        print(f"name: {self._name}") 
        print(f"Salary: {self.__salary}") 

    def get_salary(self): 
        return self.__salary

    def set_salary(self, s): 
        self.__salary = s 
    

class Manager(Employee): 
    def __init__(self, salary, name, department): 
        super().__init__(salary, name)
        self.department = department 
        
    def display_info(self):
        super().display_info() 
        print(f"Department: {self.department}")
        
class Dev(Employee): 
    def __init__(self, salary, name, Prog_lan):
        super().__init__(salary, name)
        self.progLanguage = Prog_lan

    def display_info(self):
        super().display_info()
        print(f"Language: { self.progLanguage}")



A=Manager(float(input("Salary: ")), str(input("Name of manager: ")),str(input("Name of Department: ")))
B=Dev(float(input("Salary: ")), str(input("Name of Developer: ")),str(input("Programing language: ")))
A.display_info()
print("-----")
B.display_info()