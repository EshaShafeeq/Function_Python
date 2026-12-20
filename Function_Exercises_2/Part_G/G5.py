from Function_Exercises_2.Part_B.B6 import grade

def report_card(name, *marks):
    total = 0
    for n in marks:
        total = total + n
        
    average = total/len(marks)
    grade = grade(average)
    return total, average


print(report_card("Ayesha", 78, 85, 92)) 


