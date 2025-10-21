# Bài 16: Viết chương trình xác định tốc độ di chuyển của một vật khi chạm đất.
# Người dùng nhập chiều cao h mà vật rơi tự do.
#
# Công thức: vf = sqrt(vi^2 + 2ad)
# Trong đó:
#   - vi: tốc độ ban đầu (m/s) (cho 0 nếu vật rơi tự do)
#   - a: gia tốc trọng trường (9.8 m/s²)
#   - d: chiều cao (m)

import math

vi = 0  # Vật rơi tự do, tốc độ ban đầu = 0
a = 9.8  # m/s²
h = float(input("Enter the height (m): "))

vf = math.sqrt(vi**2 + 2 * a * h)
print("Final velocity when hitting the ground is:", vf, "m/s")
