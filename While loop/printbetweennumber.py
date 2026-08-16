# start and end by user
# start to end print using while loop
start = int(input("Enter a number to start: "))
end = int(input("Enter a number to end: "))
i  = start
while i <= end:
    print(i)
    i += 1

print(f"After while loop, i = {i}")