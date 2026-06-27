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
# net_profit = calculate_profit(revenue, fixed_costs)

def check_credit_score(income, debt):
    if income <= 0:
        return False
    credit_load = (debt / income) * 100
    if credit_load > 40:
        return False
    else:
        return True

income = 40000
debt = 18000

if check_credit_score(income, debt):
    print("can get loan")
else:
    print("no")

