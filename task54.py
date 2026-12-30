languages = ["Python","C","C++","Java"]

for language in languages:
    print(language)

    #List + For Loop

marks = [78,85,92,66,89]
total = 0
for mark in marks:
    print("Marks:",mark)
  
    total = total + mark
print("Total:",total)   #now adding average part

average = total/len(marks)
print("Average:",average)
#Highest mark find krne ka concept 

highest = max(marks)
print("Highest marks:",highest)
#now adding low mark and pass fail concept

lowest = min(marks)
print("Lowest marks:",lowest)

if average >= 40:
    print("PASS")
elif average < 40:
    print("FAIL")
#Adding new feature in this code (grade calculator)...

if average >= 90:
    print("Grade:A")
elif 80 <= average < 90:
    print("Grade:B")
elif 70 <= average < 80:
    print("Grade:C")
elif 60 <= average < 70:
    print("Grade:D")
else:
  
    print("Grade:F")
