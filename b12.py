# Bài 12: Viết chương trình nhập chi phí của một bữa ăn tại nhà hàng từ người dùng.
# Chương trình sẽ tính thuế và tiền boa cho bữa ăn.
# Tiền boa = 18% của bữa ăn (chưa gồm thuế).
# Thuế = 5% của bữa ăn.
# Kết quả xuất ra: tiền thuế, tiền boa, tổng chi phí.
# Định dạng kết quả với 2 chữ số thập phân.

meal_cost = float(input("Enter the cost of the meal: "))

tip = meal_cost * 0.18
tax = meal_cost * 0.05
total = meal_cost + tip + tax

print("Tax: {:.2f}".format(tax))
print("Tip: {:.2f}".format(tip))
print("Total: {:.2f}".format(total))
