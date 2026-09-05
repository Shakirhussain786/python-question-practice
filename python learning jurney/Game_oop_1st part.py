#mini Game
#Attack or heal
import random
class player:
    def __init__(self,name):
        self.name = name
        self.hp = 20
        
    def attack(self,enemy):
        damage = random.randint(10,30)
        enemy.hp -= damage
        print(f"{self.name} attack {enemy.name} and Caused {damage} damage! ")
        
    def health(self):
        health_amount = random.randint(40,30)
        self.hp += health_amount
        if self.hp > 100:
            self.hp = 100
        else:
            print(f"{self.name} heal for {health_amount} HP! ")  
    
    def Show_status(self):
        print(f"{self.name} HP: {self.hp}")        
        
p1_name =input("set 1st player name:  ")  
p2_name =input("set 2st player name:  ")    

player1 = player(p1_name)
player2 = player(p2_name)

#Gameloop
turn = 0
while player1.hp > 0 and player2.hp > 0:
    print("---Game is Continued---")
    
    if turn % 2 == 0:
        print(f"{player1.name}'s Turn:")
        
        action = input("Attack or Heal? (a/h):  ")
        if action == "a":
            player1.attack(player2)
        elif action == "h":
            if player1.hp < 20:
                player1.health()   
            else:
                print("Hp Already full")
    else:
        print(f"Now, {player2.name}'s turn ")
        
        action = input("Attack or Heal? (a/h) :  ")
        if action == "a":
            player2.attack(player1)
        elif action == "h":
            if player1.hp < 20:
                player1.health()   
            else:
                print("Hp Already full")
            
    #Show status
    player1.Show_status()
    player2.Show_status()
    
    turn += 1
    
#result
print("\n---Game over---")  
  
if player1.hp > player2.hp:
    print(f"{player1.name} win🏆")
elif player2.hp > player1.hp:
    print(f"{player2.name} win 🏆") 
else:
    print("Match draw!!!")     
    