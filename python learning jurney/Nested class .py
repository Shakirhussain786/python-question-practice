class One:#1st class or outer class
    def Student_name(self):
        print("student name is : Muhammad")
        
    class two: #nested class or inner class
        def Student_age(self):
            print("His age is : 18")
        class three: 
            def Student_num(self):
                print("Student num is : 99")
            
cl1 = One()#to call class one
cl1.Student_name()#to call class one student name
cl2 =cl1.two()#to call 2nd class
cl2.Student_age()#to call 2nd class student age
cl3 =cl2.three() #to call 3rd class student_num
cl3.Student_num() #to call class 3rd def function or student nump