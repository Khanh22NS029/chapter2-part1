# Bài 2. Cho chuỗi biểu diễn địa chỉ email: "minhnhutvh@gmail.com"
# Rút trích và hiển thị chuỗi "gmail.com" (Đây chính là tên Host)

data = "minhnhutvh@gmail.com"
position = data.find("@")      # ⇒ 10
host = data[position + 1 :]    # Lấy phần sau @
print(host)   # Kết quả: gmail.com
# Bài 3. Cho chuỗi biểu diễn:
# "minhnhutvh@gmail.com•Sat•Jan•5•09:14:16"
# Rút trích và hiển thị chuỗi "gmail.com"

data = "minhnhutvh@gmail.com•Sat•Jan•5•09:14:16"
start_position = data.find("@")                     # ⇒ 10
end_position = data.find("•", start_position)       # ⇒ 26
host = data[start_position + 1 : end_position]
print(host)   # Kết quả: gmail.com
