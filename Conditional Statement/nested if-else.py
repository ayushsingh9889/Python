'''
Age>=18
certificate->true
'''
age = int(input("Enter your age: "))
if age >= 18:
    certificate = input("Do you have a certificate? (true/false): ")
    if certificate == "true":
        print("You are eligible for the job.")
    else:
        print("Cannot hire due to no certificate.")
else:
    print("You are not eligible for the job.")