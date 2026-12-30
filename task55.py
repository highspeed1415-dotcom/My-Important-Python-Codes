marks = []
for i in range(6):
    mark = int(input("Enter marks:"))
    marks.append(mark)

print("Your Marks:",marks)

total = sum(marks)        #total krne ke liye yeh bhi use kr skte hai....

print("Total marks:",total)

average = total / len(marks)
print("Average marks:",average)

highest = max(marks)
print("Highest mark:",highest)

lowest = min(marks)
print("Lowest marks:",lowest)

