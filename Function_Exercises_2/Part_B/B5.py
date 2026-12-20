

def max_of_three(a, b, c):
    
    largest = 0
    for n in a, b, c:
        if n > largest:
            largest = n
        
    return largest

print(max_of_three(9, 6, 11))