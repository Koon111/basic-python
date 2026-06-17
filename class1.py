class CuteCat:
    def __init__(self,cat_name,cat_age,cat_color):
        self.name=cat_name
        self.age=cat_age
        self.color=cat_color
cat1=CuteCat("Heng",5,"white")
print(f"{cat1.name}'s age is {cat1.age},color is {cat1.color}.")


class Student:
    def __init__(self,name,id):
        self.name=name
        self.id=id
        self.grades={"chinese":0,"math":0,"english":0}
    def set_grade(self,course,grade):
        if course in self.grades:
            self.grades[course] += grade
    def print_grades(self):
        print(f"学生{self.name} (学号：{self.id}) 的成绩为:")
        for course in self.grades:
            print(f"{course}: {self.grades[course]}分")
wei=Student("小魏","2401010201")
wei.set_grade("chinese",135)
wei.set_grade("math",130)
wei.set_grade("english",140)
wei.print_grades()
niu=Student("小牛","24091201007")
niu.set_grade("chinese",110)
niu.set_grade("math",120)
niu.set_grade("english",130)
niu.print_grades()
