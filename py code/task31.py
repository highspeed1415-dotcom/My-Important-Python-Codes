#Task 1

for i in range(1,51): #for i in range(2,51,2):
    if i%2 == 0:      #print(i)
       print(i)

#Task 2

a = int(input("Enter the number: "))
print("Table of",a)
for i in range(1,11):
    print(a,"*",i,"=",a*i)

#Task 3

i = 1
total = 0
while i <=100:
    total = total + i
    i = i + 1
    print("sum = ",total)

    