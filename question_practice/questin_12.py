#write a py program that print the capital alpha count value

texts = "s90hwefuhu33nhuhHUI55WHUwiU24uiCJH" 

def find_count_value(x):
    count = {
    "capital" : 0,
    "small" : 0,
    "number" : 0
   }

    for i in range(len(x)):
        if texts[i].isalpha and texts[i].isupper():
           count["capital"] += 1
        elif texts[i].isalpha and texts[i].islower():
           count["small"] += 1
        elif texts[i].isdigit:
           count["number"] += 1

    print("total count value of capital alpha:",count["capital"])
    print("total count value of small alpha:",count["small"])
    print("total count value of digits: ",count["number"])

find_count_value(texts)
