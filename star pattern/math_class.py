mornings = [
    {"cloud":"yes","wind":"strong","rain":"yes"},
    {"cloud":"yes","wind":"strong","rain":"yes"},
    {"cloud":"yes","wind":"strong","rain":"no"},
    {"cloud":"yes","wind":"strong","rain":"yes"},
    {"cloud":"yes","wind":"strong","rain":"no"}
]

total = len(mornings)
for_rain = 0
for_wind = 0

for mor in mornings:
    if mor["cloud"] == "yes":
        if mor["wind"] == "strong":
            if mor["rain"] == "yes":
                for_rain += 1
    else:
        for_wind += 1

model = (for_rain / total) * 100

print("chances of rain :",model)







