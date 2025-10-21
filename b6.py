# Bài 6: Viết chương trình tính thể tích hình trụ
# Công thức: V = π * r^2 * h
# Với r là bán kính mặt đáy, h là chiều cao của hình trụ
# r và h nhập vào từ bàn phím

import math

r = float(input("Enter radius r: "))
h = float(input("Enter height h: "))

V = math.pi * (r ** 2) * h
print("Volume of the cylinder is:", V)
