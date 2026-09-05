#write a program that read num ,alphabets,space in a paragraph and show their count value

paragraph = "hi my name is david and toady i am learing python and also i am learning meachine learm=nig currrntly  i am 25 year old."

frequency = {
    "alphabets" : 0,
    "numbers" : 0,
    "space" : 0
}

for i in paragraph:
    if i.isalpha():
        frequency["alphabets"] += 1
    elif i.isdigit():
        frequency["numbers"] += 1
    else:
        frequency["space"] += 1

print("total value in paragraph:",len(paragraph))
print("total alphabets :",frequency["alphabets"])
print("total number :",frequency["numbers"])
print("total space :",frequency["space"])