# Bài 5: Viết một chương trình nhập vào 1 chuỗi.
# Sau đó, xuất ra màn hình:
# - 5 ký tự cuối cùng
# - 5 ký tự đầu tiên
# - 4 chuỗi trên một dòng cách nhau 1 khoảng trắng
# - 4 chuỗi trên 4 dòng

st = input("Enter your string: ")

# Lấy 5 ký tự đầu tiên
first_five_characters = st[:5]

# Lấy 5 ký tự cuối cùng
last_five_characters = st[len(st) - 5:]

# 4 chuỗi trên một dòng (ngăn cách bằng khoảng trắng)
four_str_one_line = (st + " ") * 4

# 4 chuỗi trên 4 dòng (ngăn cách bằng xuống dòng)
four_str_four_line = (st + "\n") * 4

print("First five characters are: " + first_five_characters)
print("Last five characters are: " + last_five_characters)
print("Four strings of one line are: " + four_str_one_line)
print("Four strings of four line are:\n" + four_str_four_line)
