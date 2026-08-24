# Take a year as input .check if it is a leap year. A year is a leap year if it is divided by 4, but not by  100 unless it is  divisible by 400.

year = int(input("Enter the year: "))
i = year
if(i%4==0):
    print("This is an leap year")
else:
    print("this is not an leap year")