# (1) Phân tích lỗi
# Trace luồng xử lý khi gọi /getStudents
# B1: Chạy chương trình và Tạo instance app
# B2: Tạo mảng students
# B3: Dùng decoration để chọn tới phương thức get của app và định nghĩa hàm
# B4: Server khởi động và chờ request
# B5: Gọi hàm, lấy return, chuyển sang Json và trả về cho Frontend render

# Giải thích vì sao FastAPI không nên trả về string trong API JSON
# FastAPI khuyến khích trả về JSON thay vì string là vì: JSON có cấu trúc key-value đầu tiên là key đó giống như một cái nhãn giới thiệu value này là gì và có thể được dùng cho việc gì điều này tạo ra nhiều thuận lợi trong việc truy xuất dữ liệu tiếp theo thì khi trả về Json sẽ thuận tiện cho việc thêm giá trị mới vào kết quả giúp mở rộng dễ dàng hơn, ngoài ra nó còn có thể chứa nhiều kiểu dữ liệu linh hoạt hơn trong việc thao tác.
#
# Chỉ ra lỗi trong thiết kế REST endpoint (naming convention)
# Trong thiết kế REST endpoint lỗi naming convention xảy ra khi tên không đạt tiêu chuẩn khi nó đưa tên hành động vào đầu khác với tiêu chuẩn yêu cầu tên phải là một danh từ số nhiều

# (2) Sửa lỗi
# Đổi endpoint sang chuẩn RESTful
# Đảm bảo response trả về JSON array đúng chuẩn FastAPI
# Không sử dụng string concat để trả dữ liệu
from fastapi import FastAPI

app = FastAPI()
students = ["An", "Binh", "Cuong"]


@app.get("/students")
def get_students():
    return {"students": students}
