class One:#1st class or outer class
    def Student_name(self):
        print("student name is : Muhammad")
        
    class two: #nested class or inner class
        def Student_age(self):
            print("His age is : 18")
            
            
cl1 = One()#to call class one
cl1.Student_name()#to call class one student name
cl2 =cl1.two()#to call 2nd class
cl2.Student_age()#to call 2nd class student age