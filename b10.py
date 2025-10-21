# Bài 10: Viết chương trình yêu cầu người dùng nhập chiều rộng và chiều dài của một căn phòng.
# Chiều dài và chiều rộng sẽ hiển thị kiểu số dấu phẩy động.
# Hiển thị diện tích căn phòng.

width = float(input("Enter the width of the room (m): "))
length = float(input("Enter the length of the room (m): "))

area = width * length
print("The area of the room is:", area, "square meters")
