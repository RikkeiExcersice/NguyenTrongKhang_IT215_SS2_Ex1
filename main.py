from fastapi import FastAPI

app = FastAPI()

# Danh sách sinh viên
students = ["An", "Binh", "Cuong"]


# ==========================================================
# (1) PHÂN TÍCH LỖI
# ==========================================================

# Luồng xử lý của code cũ:
#
# Client
#    |
#    |---- GET /getStudents
#    |
# FastAPI gọi hàm get_students()
#    |
# return "Danh sach sinh vien: " + str(students)
#    |
# Giá trị trả về:
# "Danh sach sinh vien: ['An', 'Binh', 'Cuong']"
#    |
# FastAPI gửi chuỗi String về cho Client
#    |
# Frontend nhận được dữ liệu kiểu String
# thay vì JSON Array nên không thể xử lý
#
# ----------------------------------------------------------
# Vì sao không nên trả về String?
#
# API REST thường trao đổi dữ liệu bằng JSON.
#
# Frontend mong đợi:
#
# [
#   "An",
#   "Binh",
#   "Cuong"
# ]
#
# Nhưng API cũ trả về:
#
# "Danh sach sinh vien: ['An', 'Binh', 'Cuong']"
#
# Đây chỉ là một chuỗi văn bản.
#
# Frontend không thể duyệt dữ liệu bằng:
#
# data[0]
# data.map(...)
# for item in data
#
# vì data lúc này chỉ là một String.
#
# ----------------------------------------------------------
# Lỗi về REST Endpoint
#
# Endpoint cũ:
#
# /getStudents
#
# Không đúng quy ước RESTful vì:
#
# - Có động từ "get"
# - Dùng camelCase
#
# Chuẩn REST nên dùng:
#
# GET /students
#
# Trong REST:
#
# GET    /students
# POST   /students
# PUT    /students/{id}
# DELETE /students/{id}
#
# Endpoint chỉ nên là tên tài nguyên (students),
# còn hành động được xác định bởi HTTP Method.


# ==========================================================
# (2) PHIÊN BẢN ĐÃ SỬA
# ==========================================================

@app.get("/students")
def get_students():
    # Không nối chuỗi để trả dữ liệu.
    #
    # Chỉ cần trả trực tiếp List.
    #
    # FastAPI sẽ tự động chuyển List Python
    # thành JSON Array.
    #
    # Response:
    #
    # [
    #   "An",
    #   "Binh",
    #   "Cuong"
    # ]
    #
    return students
