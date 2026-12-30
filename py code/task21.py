name = input("Enter name of the student:")
marks1= int(input("Enter marks obtained in english:"))
marks2 = int(input("Enter marks obtained in maths:"))
marks3 = int(input("Enter marks obtained in science:"))
Total = marks1+marks2+marks3

print("\n            STUDENT SCORE REPORT            ")

print("Name of the student:",name)
print("Marks in english:",marks1)
print("Marks in maths:",marks2)
print("Marks in science:",marks3)

print("Total marks obtained in all subjects:",Total)

percentage = Total/300*100

print("Percentage:",percentage)

if percentage>=90:
    print("Grade:A+")
elif percentage>=80:
    print("Grade:A")
elif percentage>=70:
    print("Grade:B+")
else:
    print("Grade:C")
if marks1>=35 and marks2>=35 and marks3>=35:
    print("Result: PASS")
else:
    print("Result: FAIL")
