names = ["ali","hassan","ali","ali","amjad","ali","ali","ali","ali","ali","ali"]

most_reapeted = {
    "name" : 0
}
most_name = ""

for i in (len(names)):
    if i in names:
        most_reapeted["name"] += 1
        most_name = most_reapeted["name"]

    else:
        

print(most_reapeted["name"])


