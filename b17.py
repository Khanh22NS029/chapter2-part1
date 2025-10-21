# Bài 17: Khi gió thổi trong thời tiết lạnh, làm cho không khí lạnh hơn so với thực tế.
# Năm 2001, Canada, Anh và Mỹ đã áp dụng công thức tính chỉ số gió lạnh (WCI):
#   WCI = 13.12 + 0.6215*Ta - 11.37*V^0.16 + 0.3965*Ta*V^0.16
#
# Trong đó:
#   - Ta: nhiệt độ không khí (°C)
#   - V: tốc độ gió (km/h)
#
# Viết chương trình:
# - Đọc Ta và V từ người dùng
# - Tính WCI
# - Hiển thị kết quả làm tròn đến số nguyên gần nhất

import math

Ta = float(input("Enter air temperature (°C): "))
V = float(input("Enter wind speed (km/h): "))

WCI = 13.12 + (0.6215 * Ta) - (11.37 * (V ** 0.16)) + (0.3965 * Ta * (V ** 0.16))

print("Wind Chill Index (rounded):", round(WCI))
