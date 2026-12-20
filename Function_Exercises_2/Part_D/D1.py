

def  add_all(*numbers):
    sum = 0
    for num in numbers:
        sum += num
        
    return sum


print(add_all(5, 10), add_all(1, 2, 3, 4, 5))