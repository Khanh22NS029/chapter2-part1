
# Bài 8: Viết chương trình tính diện tích tam giác đều theo định lý Heron
# Yêu cầu nhập vào cạnh tam giác đều

import math

a = float(input("Enter side of the equilateral triangle: "))

# Nửa chu vi
p = (3 * a) / 2

# Công thức Heron: S = sqrt(p * (p - a) * (p - a) * (p - a))
S = math.sqrt(p * (p - a) * (p - a) * (p - a))

print("Area of the equilateral triangle (Heron) is:", S)