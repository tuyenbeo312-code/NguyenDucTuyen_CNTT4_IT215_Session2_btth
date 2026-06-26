from fastapi import FastAPI

# khởi tạo
app = FastAPI()

# danh sách khóa học mẫu
courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000,
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000,
    },
    {
        "id": 3,
        "code": "JS101",
        "name": "JavaScript Basic",
        "level": "beginner",
        "price": 1800000,
    },
]


# API 1: Kiểm tra hệ thống
@app.get("/health")
def get_check():
    return {"message": "API is running"}


# API 2: Lấy danh sách khóa học
@app.get("/courses")
def get_list():
    return courses


# API 3: Xem chi tiết khóa học
@app.get("/courses/{course_id}")
def get_courses_id(course_id: int):
    # kiểm tra id phải lớn hơn 0
    if course_id <= 0:
        return {"message": "course_id phải lớn hơn 0"}
    # duyệt qua danh sách khóa học
    for i in courses:
        # nếu tìm thấy khóa học
        if course_id == i["id"]:
            # trả về thông tin khóa học
            return i
    # nếu ko thấy trả về lỗi 
    else:
        return {"message": "Không tìm thấy khóa học"}
