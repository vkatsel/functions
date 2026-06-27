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

# BASE_DISCOUNT = 0.05
#
# def calculate_normal(price):
#     return price - price * BASE_DISCOUNT
#
# def calculate_vip(price):
#     vip_discount = 0.2
#     return price - price * vip_discount
#
# print(calculate_normal(1000))
# print(calculate_vip(1000))

# multiply = lambda x: x * 2
#
# doubled_two = multiply(2)
# print(doubled_two)

# prices = [100, 200, 300]
# # map: додаємо 10 до кожної ціни
# new_prices = map(lambda p: p + 10, prices)
# print(new_prices)

# transactions_uah = [1200, 450, 890, 15000, 320, 50]
# transactions_usd = list(map(lambda t: round(t / 41.5, 2),
#                             transactions_uah))
# print(transactions_usd)


# raw_salaries = ["  1500", "2300 ", "  1850  ", "4000"]
#
# clean_sal = list(map(lambda x: int(x.strip()), raw_salaries))
#
# print(*clean_sal)

# transfers = [50, 1500, 3200, 15, 25000, 400, 31000]
# suspicious_tranasctions = list(filter(lambda t: t < 100 or t > 20000,
#                                transfers))
# print(suspicious_tranasctions)

#
clients_r = ["Олександр", "Яна", "Костянтин", "Іван", "Марія"]
clients = list(sorted(clients_r, key = len))
print(clients)

