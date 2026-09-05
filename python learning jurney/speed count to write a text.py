import time

target_text = "Python is best language"
print("type this fast")
print(target_text)

input("Enter to start...")
Start_time = time.time()

user_input = input("\nstart typing: ")
end_time = time.time()

if user_input == target_text:
    time_taken = end_time - Start_time
    print(f"{time_taken=:.2f} sec")
else:
    print("try again")    