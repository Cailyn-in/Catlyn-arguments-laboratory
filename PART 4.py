def order_drink(drink, size="medium", iced=False):
    temperature = "iced" if iced else "hot"
    
    return f"Your order: {size} {temperature} {drink}"

print(order_drink("coffee"))
print(order_drink("chocolate", size="large"))
print(order_drink("milk tea", size="small", iced=True))
