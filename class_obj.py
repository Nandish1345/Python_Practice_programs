class Student:
   college = "BMSIT"
   
        
   def stu_details(self):
       self.name="Nandish"
       self.age="23"
       self.course="Ai FSD and Gen Ai"
    
   def display(self):
       print("name", self.name)
       print("age", self.age)
       print("Course",self.course)
       print("College", self.college)

stu = Student()

stu.stu_details()
stu.display()