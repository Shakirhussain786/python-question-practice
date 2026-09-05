class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        
    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hi",self.name, "your score is : ",sum/3)
            
        
        
    
s1 = Student("ali",[33,32,31]) 
s1.get_avg() 