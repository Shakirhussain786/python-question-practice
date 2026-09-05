#count uppercase and lowerscase character in a string and return result as a dictionary

text = "absFHRhjJSnhd"

def count_case(text):

    result = {
        "upper_case" : 0,
        "lower_case" : 0
    }

    for ch in text:
        if ch.isupper():
            result["upper_case"] += 1
        elif ch.islower():
            result["lower_case"] += 1

    return result
print("total letter:",len(text))
print(count_case(text))

                            #question 5 solved
                            #CodeWithShakir