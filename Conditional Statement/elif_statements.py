"""
elif statement
90 above 90 grade A+
81-90 grade A
71-80 grade B+
61-70 grade B
51-60 grade C+
below 50 grade C
below 40 fail
"""

marks = int(input("Enter your marks: "))
if marks >= 91 and marks <= 100:
    print("Grade A+")
elif marks >= 81:
    print("Grade A")
elif marks >= 71:
    print("Grade B+")
elif marks >= 61:
    print("Grade B")
elif marks >= 51:
    print("Grade C+")
elif marks >= 40:
    print("Grade C")
elif marks <= 39 and marks >= 0:
    print("Fail")
else:
    print("Invalid marks")
