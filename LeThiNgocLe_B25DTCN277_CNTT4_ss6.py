# Câu 1: Tính tiền thanh toán
price = int(input("Nhập giá: "))
print(f"Giá: {price}")

quantify = int(input("Số lượng: "))
print(f"Số lượng: {quantify}")

sum = price * quantify
print(f"Tổng: {sum}")
#Nếu Tổng tiền >= 1.000.000, giảm giá 10% trên Tổng tiền.
#Nếu Tổng tiền < 1.000.000, không giảm giá.
if sum >= 1000000:
    sum = sum * 0.9
    print(f"Tổng tiền sau khi giảm giá: {sum}")
else:
    print(f"Tổng tiền không được giảm: {sum}")
# Câu 2: Hệ thống đăng nhập bảo mật
password = "123456"

for i in range(3):
    password = input("Nhập mật khẩu: ")
    if password == password:
        print("Đăng nhạpa thành công")
        break 
    else:
        print("Mật khẩu sai, vui lòng nhập lại")
else:
    print("Tài khoản đã bị khoá")

# Câu 3: Thống kê lô hàng nhập 

total_product = 0
total_box = 0

while True :
    product = int(input("Nhập số lượng sản phẩm: "))
    if product < 0:
        print("Số lượng không hợp lê, bỏ qua thùng này")
    elif product == 0:
        break 
    else:
        total_product += product
        total_box =+ 1
        print(f"Tổng số thùng hàng: {total_box}")
        print(f"Tổng số sản phẩm: {total_product}")






