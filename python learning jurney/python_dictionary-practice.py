#Dictionary practice

#empty dictionary
Notebook ={
    "name":"Oppo"
}
book = True
while book == True:

    print("----NOTE BOOK----")
    print("1.Add ")
    print("2.Remove ")
    print("3.Show Keys ")
    print("4.Show Value ")
    print("5.Search ")
    print("6.Total keys ")
    print("7.Update Value ")
    print("8.Show all key & Value")
    print("9.Exit ")
    
    try:
        select = int(input("Choose Any Option:")) 
    except ValueError:
        print("enter only number")
        continue
        
    if select == 1:
        key = input("enter key: ").lower()
        value = input("enter value: ").lower()
        Notebook[key]=value
        print("added successfully...")
        
    elif select == 2:
        key = input("enter key name: ").lower()
        if key in Notebook:
            Notebook.pop(key)
            print("delete successfully")
        else:
            print("key is not in Notebook...")
            
    elif select == 3:
        print(Notebook.keys())
        
    elif select == 4:
        print(Notebook.values())   
        
    elif select == 5:
        key = input("enter key name: ").lower()
        if key in Notebook:
            print(Notebook.get(key))
        else:
            print("key is not in Notebook...")  
            
    elif select == 6:
        print("Total keys: ",len(Notebook))  
        
    elif select == 7:
        key = input("enter key name: ").lower()
        if key in Notebook:
            print("key was available")
            value = input("enter new value name: ").lower()
            Notebook[key]=value
            print("Value updated successfully")
        else:
            print("key was not in Notebook,so adding this new...")
            value = input("enter new value name: ").lower()
            Notebook[key]=value
            print("Updated")
            
    elif select == 8:
        for k in Notebook.keys():
            print("•",k)
    elif select == 9:
        print("Notebook closing...")    
        book = False  
   
    else:
        print("invalid choice!")    
        
        
            
           