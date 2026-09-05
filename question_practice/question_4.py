#write a function to compress a string like this (aaabcccddeeee  ==> a3b1c3d2e4)

text = "aaabcccdddd"

def compress(text):
    result = ""
    count = 0

    for i in range(len(text) - 1):
        if text[i] == text[i + 1]:
            count += 1
        else:
            result = result + text[i] + str(count) 
            count = 1
    result = result + text[-1] + str(count)
    return result

print("answer:",compress(text))

                            #question 4 solved
                            #CodeWithShakir