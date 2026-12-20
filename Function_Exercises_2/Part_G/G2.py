

def electricity_bill(units):
    
    if units <= 100:
        return units * 10
    
    elif units <= 200:
        return 100 * 10 + (units - 100) * 15
    
    else:
        return 100 * 10 + 100 * 15 + (units - 200) * 20

print(electricity_bill(80))    
print(electricity_bill(150)) 
print(electricity_bill(250))  