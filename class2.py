class Employee:
  def __init__(self,name,id):
      self.name=name
      self.id=id

  def print_info(self):
          print(f"员工名字；{self.name},工号:{self.id}")

class FullTimeEmployee(Employee):
    def __init__(self,name,id,monthly_salary):
        super().__init__(name,id)
        self.monthly_salary=monthly_salary
    def calculate_monthly_pay(self):
           return self.monthly_salary
class PartTimeEmployee(Employee):
    def __init__(self,name,id,daily_salary,work_days):
        super().__init__(name,id)
        self.daily_salary=daily_salary
        self.work_days=work_days
    def calculate_month_pay(self):
        return self.daily_salary*self.work_days

wei=FullTimeEmployee("哼哼","0412",3000)
niu=PartTimeEmployee("牛牛","0525",100,20)
wei.print_info()
niu.print_info()
print(wei.calculate_monthly_pay())
print(niu.calculate_month_pay())