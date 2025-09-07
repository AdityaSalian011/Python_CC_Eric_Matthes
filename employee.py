##  11-3. Employee:
class Employee:
    def __init__(self, first_name, last_name, annual_salary):
        self.f_name = first_name
        self.l_name = last_name
        self.ann_salary = annual_salary
    
    def give_raise(self, raise_amnt=5_000):
        self.ann_salary += raise_amnt
        full_name = f'{self.f_name} {self.l_name}'
        print(f'Annual salary for {full_name.title()} has been incremented by {raise_amnt}Rs.')


employee = Employee('aditya', 'salian', 10_000)
print(employee.ann_salary)
employee.give_raise()
print(employee.ann_salary)