# Bài 1. Viết chương trình nhập vào một chuỗi
# Xuất ra màn hình chuỗi ký tự hoa
# Xuất ra màn hình chuỗi ký tự có ký tự đầu là ký tự hoa
# Xuất ra màn hình chuỗi ký tự thường

st = input("Enter your string: ")

st_upper = st.upper()   # tất cả in hoa
st_title = st.title()   # chữ cái đầu in hoa
st_lower = st.lower()   # tất cả thường

print("Chuỗi in hoa: " + st_upper)
print("Chuỗi chữ cái đầu hoa: " + st_title)
print("Chuỗi thường: " + st_lower)
