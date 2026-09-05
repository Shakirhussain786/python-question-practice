#Creating Gmail.com
Email =input("Creating a New email :")
k,j,d=0,0,0
if len(Email) >=6:
    if Email[0].isalpha():
        if("@" in Email) and (Email.count("@") ==1):
            if (Email[-4]==".") ^ (Email[3]=="."):
                for i in Email:
                    if i==i.isspace():
                        k+1
                    elif i.isalpha():
                        if i==i.upper():
                            j =1
                    elif i.isdigit():
                        continue
                    elif i=="_"  or i=="." or i=="@":
                        continue
                    else:
                        d=1   
                if k==1  or j==1 or d==1:
                    print("wrong")    
            else:
                print(". mistak")   
        else:
            print("@ use One time")   
    else:
        print("1st character must be alphabet")    
else:
    print("Email length must be  greater than 6 character") 
    
print(f"Your email is {Email}")    