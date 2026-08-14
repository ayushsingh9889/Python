# Explicit type conversion in Python
num1 ="100"
num2 = "200"
num3 = int(num1)
num4 = int(num2)
print(num3 + num4)  # This will add the integers and output "300"
print(num1,type(num1))  # This will output "100 <class 'str'>"
print(num2,type(num2))  # This will output "200 <class 'str'>"
print(num3,type(num3))  # This will output "100 <class 'int'>"
print(num4,type(num4))  # This will output "200 <class 'int'>"

a="100.9"
print(float(a),type(float(a)))  # This will output "100.9 <class 'float'>"
print(int(float(a)),type(int(float(a))))  # This will output "100 <class 'int'>"