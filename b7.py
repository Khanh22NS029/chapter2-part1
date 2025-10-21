
# Bài 7: Viết chương trình tính diện tích tam giác theo công thức:
# S = 1/2 * a * b * sin(C)
# hoặc S = 1/2 * b * c * sin(A), ...
# Yêu cầu nhập vào 3 cạnh và các góc A, B, C (radian)

import math

a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))

A = float(input("Enter angle A (radian): "))
B = float(input("Enter angle B (radian): "))
C = float(input("Enter angle C (radian): "))

# Dùng công thức S = 1/2 * a * b * sin(C)
S = 0.5 * a * b * math.sin(C)

print("Area of the triangle is:", S)