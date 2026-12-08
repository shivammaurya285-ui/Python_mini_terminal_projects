
print("STUDENT RESULT ANALYZER")

subejcts=["Science","Maths","Art","G.K","SST"]
marks=[]
for subject in subejcts:
    score=int(input(f"enter the marks of {subject}:"))
    marks.append(score)



total=0
highest=0
lowest=101
for mark in marks:
    total+=mark
    if mark>highest:
        highest=mark
    if mark<lowest:
      lowest=mark
    


avrg=round(total/len(marks),2)


print()
print("the average marks are :",avrg)
print()
if avrg >= 90:
    print(" grade : A")
elif avrg >= 75:
    print(" grade : B")
elif avrg >= 60:
    print(" grade : C")
else:
    print(" grade : D")


print()
print("the highest marks is : ",highest)
print()
print("the lowest marks is: ",lowest)




