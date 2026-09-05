#find the most reapeated words in a paragraph?
paragraph = "apple banana orange yellow pink blackapple banana orange yellow pink black white black aoole black white black aoole black"

words = paragraph.split() #it will saperate all text into a list

data = {}

for word in words:
    if word in data:
        data[word] += 1
    else:
        data[word] = 1

most_repated_word = ""
max_count = 0

for word in data:
    if data[word] > max_count:
        max_count = data[word]
        most_repated_word = word

print("most repeated words:", most_repated_word)
print("count value:",max_count)

                                #question 1 solved
                                #CodeWithShakir
                                