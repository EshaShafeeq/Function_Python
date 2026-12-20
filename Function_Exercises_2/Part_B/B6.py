
def grade(marks):
    
    if marks >= 80:
        return "A"
    
    elif 70 <= marks <= 79:
        return "B"
    
    elif 60 <= marks <= 69:
        return "C"
    
    elif 50<= marks <= 59:
        return "D"
    
    else:
        return"Fail"
    
print(grade(33))