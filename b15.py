# Bài 15: Năng lượng Q cần để thay đổi ΔT nhiệt độ (ΔT > 0) của M gram nước:
# Công thức: Q = M × C × ΔT
# Trong đó:
#   - M: khối lượng nước (gram)
#   - C: nhiệt dung riêng của nước (4.186 J/g°C)
#   - ΔT: độ thay đổi nhiệt độ (°C)
# Q có đơn vị Joules
#
# Yêu cầu:
# - Đọc khối lượng nước và ΔT từ người dùng
# - Hiển thị tổng năng lượng cần thiết (Joules)
# - Tính chi phí điện khi thay đổi ΔT đó, với:
#     1 Joule = 2.777e-7 kWh
#     Giá điện: 8.9 cent / kWh

C = 4.186  # J/g°C
mass = float(input("Enter mass of water (grams): "))
delta_T = float(input("Enter temperature change ΔT (°C): "))

# Năng lượng (Joules)
Q = mass * C * delta_T

# Đổi sang kWh
Q_kWh = Q * 2.777e-7

# Chi phí (USD cents)
cost_cents = Q_kWh * 8.9

print("Energy required (Joules):", Q)
print("Energy required (kWh):", Q_kWh)
print("Cost (cents):", cost_cents)
