# def calculate_expr(x):
#     result = x ** 2 + 2
#     return result
#
# a = calculate_expr(3)
# print(a)

# def calculate_profit(rev, costs):
#     if costs > rev:
#         return rev - costs
#
#     return (rev - costs) - (rev - costs) * 0.18
#
# revenue = 500000
# fixed_costs = 350000
#
# net_profit = calculate_profit(rev=revenue, costs=fixed_costs)

# def check_credit_score(income, debt):
#     if income <= 0:
#         return False
#     credit_load = (debt / income) * 100
#     if credit_load > 40:
#         return False
#     else:
#         return True
#
# income = 40000
# debt = 18000
#
# if check_credit_score(income, debt):
#     print("can get loan")
# else:
#     print("no")

#
# def converter(amount, r, fee_percent = 0):
#     total_suma = amount * r
#     fee = total_suma * fee_percent
#     return total_suma - fee
#
# suma = 1000
# rate = 45
#
# print(f"Your money is {converter(suma, rate, 0.03)}")

# def calculate_bonus(sales, rate, min_bonus=1500):
#     bonus = sales * rate
#     if bonus < min_bonus:
#         return min_bonus
#     return bonus
#
# manager1 = calculate_bonus(50000, 0.05)
# manager2 = calculate_bonus(10000, 0.05, min_bonus=3000)
# manager3 = calculate_bonus(10000, 0.05, 3000)
# manager4 = calculate_bonus(rate=0.05, sales=10000)
#
# print(f"Бонус першого менеджера: {manager3}")
# print(f"Бонус другого менеджера: {manager4}")


def analyze_branches(target, *args):
    total_revenue = sum(args)
    successful_stores = 0
    for store in args:
        if store > target:
            successful_stores += 1

    print(f"Your total revenue is: {total_revenue}")
    print(f"There are {successful_stores} successful stores ")

    return total_revenue, successful_stores


suma, count = analyze_branches(50000, 42000, 53000, 48000, 125000)
print(suma, count)

# def calculate_expr(x):
#     result = x ** 2 + 2
#     return result
#
# a = calculate_expr(3)
# print(a)

# def calculate_profit(rev, costs):
#     if costs > rev:
#         return rev - costs
#
#     return (rev - costs) - (rev - costs) * 0.18
#
# revenue = 500000
# fixed_costs = 350000
#
# net_profit = calculate_profit(rev=revenue, costs=fixed_costs)

# def check_credit_score(income, debt):
#     if income <= 0:
#         return False
#     credit_load = (debt / income) * 100
#     if credit_load > 40:
#         return False
#     else:
#         return True
#
# income = 40000
# debt = 18000
#
# if check_credit_score(income, debt):
#     print("can get loan")
# else:
#     print("no")

#
# def converter(amount, r, fee_percent = 0):
#     total_suma = amount * r
#     fee = total_suma * fee_percent
#     return total_suma - fee
#
# suma = 1000
# rate = 45
#
# print(f"Your money is {converter(suma, rate, 0.03)}")

# def calculate_bonus(sales, rate, min_bonus=1500):
#     bonus = sales * rate
#     if bonus < min_bonus:
#         return min_bonus
#     return bonus
#
# manager1 = calculate_bonus(50000, 0.05)
# manager2 = calculate_bonus(10000, 0.05, min_bonus=3000)
# manager3 = calculate_bonus(10000, 0.05, 3000)
# manager4 = calculate_bonus(rate=0.05, sales=10000)
#
# print(f"Бонус першого менеджера: {manager3}")
# print(f"Бонус другого менеджера: {manager4}")

#
# def analyze_branches(target, *args):
#     total_revenue = sum(args)
#     successful_stores = 0
#     for store in args:
#         if store > target:
#             successful_stores += 1
#
#     print(f"Your total revenue is: {total_revenue}")
#     print(f"There are {successful_stores} successful stores ")
#
#     return total_revenue, successful_stores
#
#
# suma, count = analyze_branches(50000, 42000, 53000, 48000, 125000)
# print(suma, count)

def calculate_total(*args):
    total_bonus = 0

    for n in args:
        if n < 10000:
            total_bonus += 0
        elif 10000 <= n <= 50000:
            total_bonus += n * 0.05
        elif n > 50000:
            total_bonus += n * 0.1


    return total_bonus

print(f"Your total is {calculate_total(5000, 12000, 60000, 8000)}")

