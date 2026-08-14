# Take  the  user's age as input. Check and print whether the user is eligible to vote or not and  whether they are a senior citizen or not. (Assume the voting age is 18 and the senior citizen age is 60)
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")
     
if age >= 60:
    print("You are a senior citizen.")
else:
    print("You are not a senior citizen.")