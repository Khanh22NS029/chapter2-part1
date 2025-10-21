

# Bài 9: Chạy chương trình Bài 7 với dữ liệu tam giác đều
# (giá trị cạnh tam giác bằng với cạnh nhập ở Bài 8)
# So sánh kết quả diện tích với kết quả Bài 8

# Giả sử tam giác đều cạnh a
import math

a = float(input("Enter side of the equilateral triangle: "))

# Với tam giác đều: các góc = π/3 rad
A = B = C = math.pi / 3

# Áp dụng công thức S = 1/2 * a * b * sin(C), ở đây a = b
S_bai7 = 0.5 * a * a * math.sin(C)

# Công thức Heron ở Bài 8
p = (3 * a) / 2
S_bai8 = math.sqrt(p * (p - a) * (p - a) * (p - a))

print("Area (Bài 7) is:", S_bai7)
print("Area (Bài 8) is:", S_bai8)

# Đánh giá
if abs(S_bai7 - S_bai8) < 1e-6:
    print("Kết quả giống nhau → Công thức Bài 7 và Bài 8 đều đúng.")
else:
    print("Kết quả khác nhau → Cần xem lại công thức.")
