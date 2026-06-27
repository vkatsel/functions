# x = 10
#
# def my_func():
#     x = 20
#     print(f"Всерeдині функції: {x}")
#
# my_func()
# print(f"Зовні функції: {x}")

# TAX_RATE = 0.20
#
# def calculate_price(price):
#     final_price = price + price * TAX_RATE
#     return final_price
#
# print(f"Final price is {calculate_price(200)}")

BASE_DISCOUNT = 0.05

def calculate_normal(price):
    return price - price * BASE_DISCOUNT

def calculate_vip(price):
    vip_discount = 0.2
    return price - price * vip_discount

print(calculate_normal(1000))
print(calculate_vip(1000))