

def price_after_discount(price, discount=10):
    discount_price = price / discount
    new_price = price - discount_price
    
    return new_price


print(price_after_discount(2000), price_after_discount(2000, 25)) 
