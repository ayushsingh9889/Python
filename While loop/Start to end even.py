#  print the nummber between start and end even number
start = int(input("Enter a number to start:"))
end = int(input("Enter a nummber to  end:"))
i = start
while i <= end:
    if i%2==0:
        print(i, end=" ")
    i += 1