class Student:
   college = "BMSIT"
   
    
#    def name(self):
#         print(f"My name is Nandish")
    
#    def age(self):
#         print("I am 23 yeasr old")
    
#    def course(self):
#         print("Ai FSD and Gen Ai")
        
   def stu_details(self):
       self.name="Rahul"
       self.age="23"
       self.course="Ai FSD and Gen Ai"
    
   def display(self):
       print("name", self.name)
       print("age", self.age)
       print("Course",self.course)
       print("College", self.college)

stu = Student()

# stu.name()
# stu.age()
# stu.course()
stu.stu_details()
stu.display()