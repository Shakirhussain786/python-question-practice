# for list practice 
games = ["pubg","freefire","Candy Crush","subway surfer"]
print(games[3])
print(len(games)) 
print("pubg"in games)

print("All Your Games")
for game in games:
    print(game)
    
games.append("Horror game")
games.remove("freefire")
games.insert(1,"cloud oppo")
games.sort()
games.reverse()
#games.clear()
#print(games.index("pubg"))
print(games.count("pubg"))
print(games)