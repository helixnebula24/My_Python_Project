# def copy_bill(pages, side_mode):
#     if side_mode == "single":
#         return pages * 2
#     elif side_mode == "double":
#         if pages % 2 == 0:
#             return (pages // 2) * 3
#         else:
#             return ((pages + 1) // 2) * 3
# print(copy_bill(side_mode="double", pages=14))
# print(copy_bill(14, "double"))

# def show_cost(kg):
#     print(kg * 40)

# def get_cost(kg):
#     return kg * 40

# a = show_cost(3)
# b = get_cost(3)

# SERVICE_FEE = 30

# def item_total(price, quantity):
#     return price * quantity

# def add_fee(total):
#     return total + SERVICE_FEE

# orders = [2, 4, 1]
# day_total = 0

# for q in orders:
#     day_total = day_total + add_fee(item_total(60, q))
#     print(day_total)

# def stitch_bill(items, mode="regular"):
#     if mode == "regular":
#         return items * 150
#     elif mode == "urgent":
#         return items * 220

# print(stitch_bill(mode="regular", items=4))


SINGLE_RATE = 2
DOUBLE_RATE = 3
day_total = 0

side_mode = "single"

def order_bill(pages, side_mode = "single"):
    if side_mode == "single":
        return pages * SINGLE_RATE
    elif side_mode == "double":
        if pages % 2 == 0:
            return (pages // 2) * DOUBLE_RATE
        else:
            return ((pages + 1) // 2) * DOUBLE_RATE

bill_1 = order_bill(7, side_mode="double")
bill_2 = order_bill(10, side_mode="single")
bill_3 = order_bill(4)
bill_4 = order_bill(15, side_mode="double")
bill_5 = order_bill(6, side_mode="double")

orders = [bill_1, bill_2, bill_3, bill_4, bill_5]
for bill in orders:
    print("Order", orders.index(bill) + 1,":", bill)
    day_total = day_total + bill
print("Day total:", day_total)


