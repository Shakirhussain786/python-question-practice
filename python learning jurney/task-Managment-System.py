#Task Management System
def task():
    tasks = []
    print("_____Task Management System _____")#title
    
    
    total_task =int(input("Enter how many task you want to add : ")) 
    for i in range(1,total_task+1):#user jitna type karyga utna ye loop chalyga 
        task_name = input(f"Enter task {i}: ")#ye wala loop chalyga
        tasks.append(task_name)# or jobi user input dyga wo is empty list mai add hoga
        
    print(f"Today tasks is \n{tasks}") 
    
    while True:
        operation =int(input("Choose Option \n1.Add\n2.update\n3.delete\n4.veiw\n5.exit")) 
        if operation == 1:
            add =input("Enter task you want to add ")
            tasks.append(add)
            print(f"Task {add} has been added successfully")
            
            
        elif operation == 2:
            update_val = input("Enter the task that you want to update ") 
            if update_val in tasks:
                up =input("Enter a new task ")
                ind =tasks.index(update_val)
                tasks[ind] = up
                print(f"Updates task {up}")
                
        elif operation == 3:
            del_val =input("Enter task you want to delete")   
            if del_val in tasks:
                ind =tasks.index(del_val)
                del [ind]
                print(f"Task {del_val} has been deleted successfully")
                
        elif operation == 4:
            print(f"Total task ={tasks}")     
            
              
        elif operation == 5:#jab tak user 5 input nahi karyga tabtak ye exit nahi hoga (5 = exit)
            print("Program are Closing.....")
            break
        else:
            print("Invalid input""")   
a1 = task()      
print(a1)