#Random password ganerator
import random
import string

def password_ganerator():
    print("Ganerating random password.....")
    length =int(input("Enter desire password length :").strip()) 
    include_uppercase =input("Want uppercase leter? (yes/no) :").strip().lower()
    include_special =input("Want special character leter? (yes/no) :").strip().lower()
    include_digits =input("Want digit ? (yes/no) :").strip().lower()
    
    if length < 4:
        print("Password must be at least 5 character!")
        return
     
    lower = string.ascii_lowercase# for a to z all small character/built in funtion
    print(lower)
    uppercase = string.ascii_uppercase if include_uppercase == "yes" else ""
    special =string.punctuation if include_special == "yes" else ""
    digits =string.digits if include_digits == "yes" else ""
    all_character = lower +uppercase + special + digits
    
    required_characters =[]
    if include_uppercase == "yes":
        required_characters.append(random.choice(uppercase))
    if include_special == "yes":
        required_characters.append(random.choice(special))    
    if include_digits == "yes":
        required_characters.append(random.choice(digits))    
        
    
    
password_ganerator()