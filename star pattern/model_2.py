bowlers = [
    {"name" : "karim","balls" : 20,"boundaries" : 5,"wickets" :3},
    {"name" : "sadiq","balls" : 20,"boundaries" : 2,"wickets" :1},
    {"name" : "imran","balls" : 20,"boundaries" : 4,"wickets" :4},
    {"name" : "nadeem","balls" : 5,"boundaries" : 0,"wickets" :1}
]

best_bowler = ""
best_boundary = ""
best_wicket = -1

for bowler in bowlers:
    boundarie_friction = (bowler["boundaries"] / bowler["balls"]) * 100
    wicket_friction = (bowler["wickets"] / bowler["balls"]) * 100

    

    