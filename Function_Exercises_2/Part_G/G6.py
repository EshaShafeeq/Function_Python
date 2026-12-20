def atm(balance, amount):
    if amount <= 0:
        return "invalid amount"
    elif amount > balance:
        return "Amount exceeds the limit"
    elif amount / 500 == 0:
       return "Enter a multiple of 500"  
    elif balance >= amount:
        new_balance = balance - amount
        return(f"please collect your cash, New Balance = {new_balance}")
    else:
        return "try again"
    
    return new_balance, balance


print(atm(10000, 3500)) 
print(atm(10000, 2300)) 
print(atm(2000, 5000)) 