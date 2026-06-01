# Danh sách đơn hàng ban đầu
# delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
# Thêm đơn hàng mới vào cuối danh sách
# delivery_orders.append("GE004")
# Chèn đơn hàng hỏa tốc vào đầu danh sách
# delivery_orders.insert(0, "GE000")
# Sửa mã đơn hàng GE002 thành GE002-UPDATED
# delivery_orders[1] = "GE002-UPDATED"
# Xóa đơn hàng bị khách hủy
# delivery_orders.remove(3)
# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
# delivery_orders.pop()
# print("Danh sách đơn hàng còn lại:", delivery_orders)
# print("Đơn hàng được bàn giao:", transferred_order)

""" (1) Phân tích lỗi
Hãy trả lời các câu hỏi sau:
Sau khi chạy dòng lệnh dưới đây, danh sách delivery_orders thay đổi như thế nào?
delivery_orders.insert(0, "GE000")
sẽ thêm đơn hàng GE000 vào vị trí index = 0
Vì sao dòng sau sửa sai đơn hàng cần cập nhật?
delivery_orders[1] = "GE002-UPDATED"
vì trước đó có đã thêm 1 sản phẩm vào vị trí đầu tiên, mà cập nhật ở vị trí index = 1 thì sẽ update của sản phẩm GE001 thay vì GE002
Sau khi chèn "GE000" vào đầu danh sách, "GE002" đang nằm ở index nào?
nằm ở index = 2
Vì sao dòng sau gây lỗi?
delivery_orders.remove(3)
Phương thức remove() xóa phần tử theo giá trị hay theo vị trí?
remove xóa theo giá trị nên khi remove(3) sẽ lỗi
Muốn xóa đơn hàng "GE003-CANCEL", cần viết lệnh như thế nào?
delivery_orders.remove("GE003-CANCEL")
Phương thức pop() có tác dụng gì?
xóa 1 phần tử tại 1 vị trí
Vì sao chương trình báo lỗi khi in biến transferred_order?
bởi vì chưa khởi tạo biến transferred_order để chứa giá trị trả về của pop()
Muốn lưu lại đơn hàng vừa lấy ra bằng pop(), cần viết lệnh như thế nào?
transferred_order = delivery_orders.pop()
"""

# (2) Sửa lỗi
# Viết lại source code đúng chuẩn.
# Đảm bảo hệ thống chuẩn hóa chính xác theo yêu cầu:
# - Danh sách đơn hàng còn lại: ['GE000', 'GE001', 'GE002-UPDATED']
# - Đơn hàng được bàn giao: GE004

delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
delivery_orders[2] = "GE002-UPDATED"
delivery_orders.remove("GE003-CANCEL")
transferred_order = delivery_orders.pop()
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)