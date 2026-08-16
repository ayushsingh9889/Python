#  Print the  number between start and end which are divided by 3 and 4

start = int(input("Enter a number to start:"))
end = int(input("Enter a nummber to  end:"))

i = start
while i<=end:
    if(i%3==0 and i%4==0):
        print(i)
    i+=1