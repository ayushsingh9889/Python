# A student scored marks in 3 subjects.  Take  all three as input , calculate the total and average, and print both using an F-string. (Assume each subject is out of 100 marks)
subject1 = float(input("Enter marks for subject 1: "))
subject2 = float(input("Enter marks for subject 2: "))
subject3 = float(input("Enter marks for subject 3: "))
total = subject1 + subject2 + subject3
average = total / 3
print(f"Total marks: {total}, Average marks: {average}")

