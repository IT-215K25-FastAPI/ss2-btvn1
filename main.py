# (1) Phân tích lỗi
# Trace luồng xử lý khi gọi /getStudents
# B1: Tạo instance app
# B2: Tạo mảng students
# B3: Dùng decoration để chọn tới phương thức get của app
# B4: Định nghĩa hàm get_students
# B5: Chạy code

# Giải thích vì sao FastAPI không nên trả về string trong API JSON
# FastAPI khuyến khích sử dụng kiểu JSON thay vì string là do cấu trúc key-value của JSON rất dễ mở rộng ví dụ trong một API cần bổ sung thông tin gì chỉ cần thêm trường mới mà không cần thay đổi cấu trúc. Ngoài ra việc chứa được nhiều kiểu dữ liệu giúp cho chương trình xử lý linh hoạt với các dữ liệu khác nhau, thay vì chỉ một dòng dữ liệu không rõ thuộc tính.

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
