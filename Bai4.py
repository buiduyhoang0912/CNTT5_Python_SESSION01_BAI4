"""
1. phân tích 
input : 
+ mã bệnh nhân (str)
+ nhiêt độ cơ thể (float)
+ nhịp tim (int )
output :
+ kiểu dữ liệu : type()
+ thông báo : print 
- đề xuất 2 kiểu ép kiểu : 
+ ép trực tiếp : bọc kiểu dữ liệu ngoài input 
+ ép gián tiếp : để nhập input mặc định ở dạng chuỗi , sau rồi tạo biến để ép kiểu ở dưới
- so sánh 
* ép trực tiếp 
+ ít biến hơn 
+ ngắn gọn súc tích 
+ hơi khó debug(lỗi nhập liệu và ép kiểu cùng xảy ra ở 1 dòng)
* ép dán tiếp 
+ nhiều biến 
+ dài dòng
+ dễ debug (lỗi dòng nào biết nguyên nhân dòng đó)
"""
# code 
a = input("Mã bệnh nhân : ")
b = float(input("Nhiệt độ cơ thể : "))
c = int(input("Nhịp tim : "))

print("--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print(f"Mã bệnh nhân : {a}")
print(f"Nhiệt độ cơ thể {b} độ C")
print(f"=> Kiểu dữ liệu hệ thống ghi nhận : {type(b)}")
print(f"Nhịp tim : {c} nhịp/phút")
print(f"=> Kiểu dữ liệu hệ thống ghi nhận : {type(c)}")
print("------------------------------")
print("Thông báo : Dữ liệu hợp lệ . Màn hình Monitor đã sẵn sàng kết nối !")