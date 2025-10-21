# Bài 14: Viết một chương trình đọc hai số nguyên a và b từ người dùng.
# Chương trình sẽ tính toán và hiển thị:
# - Tổng của a và b
# - Hiệu của a và b
# - Tích của a và b
# - Thương của a chia cho b
# - Phần còn lại khi a được chia cho b
# - Kết quả của log10(a)
# - Kết quả của a^b

import math

a = int(input("Enter integer a: "))
b = int(input("Enter integer b: "))

# Tính toán
sum_ab = a + b
diff_ab = a - b
prod_ab = a * b
quot_ab = a / b if b != 0 else "undefined (division by zero)"
mod_ab = a % b if b != 0 else "undefined (division by zero)"
log_a = math.log10(a) if a > 0 else "undefined (log of non-positive number)"
pow_ab = a ** b

# Xuất kết quả
print("Sum (a + b):", sum_ab)
print("Difference (a - b):", diff_ab)
print("Product (a * b):", prod_ab)
print("Quotient (a / b):", quot_ab)
print("Remainder (a % b):", mod_ab)
print("log10(a):", log_a)
print("a^b:", pow_ab)
