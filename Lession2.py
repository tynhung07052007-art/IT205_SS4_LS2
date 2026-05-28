# Hệ thống output :
# Nhập doanh thu Ngày 1: 4000000
# Nhập doanh thu Ngày 2: 6000000
# ...
# Nhập doanh thu Ngày 7: 5500000
# BÁO CÁO DOANH THU TUẦN RIKKEI STORE
# Tổng doanh thu cả tuần: 35000000 VND 
# Doanh thu trung bình mỗi ngày: 5000000 VND 
# Số ngày đạt doanh thu mục tiêu (>= 5000000 VND ) : 2 ngày 
# yêu cầu 1: 
#     sử dụng vòng lập biết trước số lần lập cho lập đúng trong 7 lần 
#     yêu cầu người dùng nhập vào doanh thu của từng ngày(in ra thông báo của từng ngày)
# yêu cầu 2:
#     Sử dụng các biến tích lũy tính toán để thực hiện các chức năng nhỏ sau:
#         1.Tổng doanh thu của cả tuần 
#         2.Doanh thu trung bình mỗi ngày trong tuần 
# yêu cầu 3: 
#     Đếm trong tổng 7 ngày doanh thu thì có bao nhiêu ngày đạt doanh thu >= 5000000 VND.
    
tongDoanhThu = 0
mucTieuTrongNgay = 0
for i in range(1,8): 
    doanhThu = int(input(f"Nhập doanh thu của Ngày{i}:"))
    tongDoanhThu += doanhThu
if doanhThu >= 5000000 :
    mucTieuTrongNgay += 1
doanhThuTb = tongDoanhThu / 7
print("\n---BÁO CÁO DOANH THU TRONG TUẦN RIKKEI STRORE---\n")
print(f"Tổng doanh thu cả tuần: {tongDoanhThu} VND")
print(f"Doanh thu trung bình mỗi ngày: {int(doanhThuTb)} VND")
print(f"Các ngày đạt được doanh thu mục tiêu(>= 5000000 VND) trong 7 ngày : {mucTieuTrongNgay} ngày ")