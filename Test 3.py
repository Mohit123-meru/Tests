
average = 0
student_marks = {"Marcus" : "23/25", "Akira" : "25/25", "Smayan" : "5/25", "karthik" : "5/25", "krithika" : "22/25"}

def avg (average):
    while average == 0:
        m1 = student_marks["Akira"]
        m2 = student_marks["karthik"]
        m3 = student_marks["krithika"]
        m4 = student_marks["Marcus"]
        m5 = student_marks["Smayan"]
        average = (m1 + m2 + m3 + m4 + m5) / 5
    return avg(average)

print ("The highest marks are : ", min(student_marks["Akira"], student_marks["karthik"], student_marks["krithika"], student_marks["Marcus"], student_marks["Smayan"]))
print ("The lowest marks are : ", max(student_marks["Akira"], student_marks["karthik"], student_marks["krithika"], student_marks["Marcus"], student_marks["Smayan"]))

search = input ("Enter a name : ")
if search in student_marks:
    print (search, end = "'s Marks are : ")
    print (student_marks[search])
else:
    print ("Student not found.")