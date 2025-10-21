# Bài 11: Viết chương trình đọc chiều dài và chiều rộng của một cánh đồng từ người dùng.
# Hiển thị diện tích của cánh đồng theo đơn vị tính là Mẫu Anh.
# Gợi ý: 1 Mẫu Anh = 43,560 m²

length = float(input("Enter the length of the field (m): "))
width = float(input("Enter the width of the field (m): "))

area_m2 = length * width
area_acre = area_m2 / 43560

print("The area of the field is:", area_acre, "acres")
