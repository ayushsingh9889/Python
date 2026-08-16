# start and end, print start to end
# Start number → End number → Add every number in between → Print the total
start = int(input("Enter a number to start: "))
end = int(input("Enter a number to end: "))
total = 0
for i in range(start,end+1):
    total+=i
print(total)