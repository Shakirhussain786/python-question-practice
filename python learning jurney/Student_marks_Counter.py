

## ---Number Counter---

class Student_data():
    def __init__ (self):
        ##creating empty list for store data
        self.number = []
    #taking input from user 
    def input_numbers(self):
        n = int(input("Enter Your total Subject : ")) 
        
        for i in range(n):
            value = int(input(f"Enter your marks {i+1} : ")) 
            self.number.append(value)
    
    #showing numbers that you enter      
    def show_numbers(self):
        print("\n---You entered These numbers---\n")  
        print(f"Your Numbers : {self.number}")
    # adding all number that user enterd
    def results(self):
        sum_numbers = sum(self.number)
        print("\nThe Sum Of All Your Number is : ",sum_numbers)
        
def main():
    print("\t\t---Student Marks Counter---")
     
obj = Student_data()   
obj.input_numbers()
obj.show_numbers()
obj.results()
print("Program are closed...")