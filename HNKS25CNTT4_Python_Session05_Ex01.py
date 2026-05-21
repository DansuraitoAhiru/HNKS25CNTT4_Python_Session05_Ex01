# code gốc
# branch_count = int(input("Nhập số lượng chi nhánh: "))
# month_count = 3

# for month in range(1, month_count + 1):
#     for branch in range(1, branch_count + 1):
#         revenue = int(
#             input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
#         )

# for month in range(1, month_count + 1):
#     for branch in range(1, branch_count + 1):
#         print(f"Chi nhánh {branch}, tháng {month}: "f"{revenue} triệu đồng")

# Phân tích lỗi:
# lỗi ở việc đặt month_count ở vòng lặp ngoài và đặt branch_count ở vòng lặp trong mà 1 vòng lặp ngoài sẽ chạy hết các vòng lặp trong
# dễ hiểu thì nếu ngoài lặp 3 lần trong lặp 2 thì lần lặp ngoài 1 sẽ phải chạy đủ hết 2 vòng lặp trong rồi mới quay lại lặp ngoài lần 2
# nên theo yêu cầu nguyệt vụ, vòng ngoài phải duyệt nhánh, vòng trong lặp theo tháng

# sửa
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )
    print()

print("------------- KẾT QUẢ --------------")
for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        print(f"Chi nhánh {branch}, tháng {month}: "f"{revenue} triệu đồng")
    print()