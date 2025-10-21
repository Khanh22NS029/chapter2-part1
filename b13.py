# Bài 13: Viết chương trình đọc một số nguyên dương n từ người dùng
# và sau đó hiển thị tổng của tất cả các số nguyên từ 1 đến n.
# Công thức: sum = n(n + 1) / 2

n = int(input("Enter a positive integer n: "))

sum_n = n * (n + 1) // 2
print("The sum of integers from 1 to", n, "is:", sum_n)
