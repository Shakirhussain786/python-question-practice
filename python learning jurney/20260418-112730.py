#Atack & heal Game
import random
class player:
    def __init__(self,name):
        self.name = name
        self.hp = 20
    
    def attack(self,enemy):
        #add weapon System
        print(" Choose Gun ")
        print("1.AKM , Damage : 10")
        print("2.M416, Damage : 15")
        print("3.AWM , Damage : 19") 
        print("4.random, Damage   ")
            
        choose = int(input("Select Weapon: ")) 
        if choose == 1:
            enemy.hp -= 10
            print(f"{self.name} Attack {enemy.name} with Gun AKM and give 10 Damage!")
           
        elif choose == 2:
            enemy.hp -= 15
            print(f"{self.name} Attack {enemy.name} with Gun M416 and give 15 Damage!")
            
        elif choose == 3:
            enemy.hp -= 19
            print(f"{self.name} Attack {enemy.name} with Gun AWM and give 19 Damage!")
                
        elif choose == 4:
            damage = random.randint(5,18)
            enemy.hp -= damage
            print(f"{self.name} attack on {enemy.name} & caused {damage} damage! ")
        else:
            print("Invalid choose...!")
            
            
    def health_bar(self):
        heal_amount = random.randint(5,18)
        self.hp += heal_amount
        print(f"{self.name} heal {heal_amount} Hp")
        
    def Show_status(self):
        print(f"{self.name} HP: {self.hp}") 
        
        
player1_name = input("Set player1 Name: ")
player2_name = input("Set player2 Name: ")

player1 = player(player1_name)
player2 = player(player2_name)

#game loop
turn = 0
while player1.hp > 0 and player2.hp > 0:
    print("...---Game Start---....")
    
    if turn % 2 == 0:
        print(f"{player1_name}'s turn")
        action = input("Attack Or Heal (a/h): ")
        if action == "a":
            player1.attack(player2)
        elif action == "h":
            if player1.hp >= 20:
                print("Hp is Already full...")
            else:
                player1.health_bar()   
                
    else:
        print(f"Now,{player2_name}'s turn")
        action = input("Attack or heal(a/h): ")    
        if action == "a":
            player2.attack(player1)
        elif action == "h":
            if player2.hp >= 20:
                print("Hp is already full...")
            else:
                player2.health_bar()   
                
    player1.Show_status()
    player2.Show_status()
        
    turn += 1
    
#Game win Check
print("__---Game Over---__")   
if player1.hp > player2.hp:
    print(f"{player1.name} WIN 🏆")
    
elif player2.ho > player1.hp:
    print(f"{player2.name} WIN 🏆")  
    
else:
    print("Match Draw...")    
    
    #today add weapon system 
    # next will add advanced healing system