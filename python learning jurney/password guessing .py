#password finderp
import time #time import

password = "126" #our password

print("cracking password...")
for i in range(1000):
    guess = str(i). zfill(3)#zfill mean 3line
    print("trying",guess)
    time.sleep(0.05)
    
    if guess == password:
        print("password found 💀")
        print("password is ",guess)
        break
        
print("mission successful") 