from fastapi import FastAPI,HTTPException
from typing import Optional

app = FastAPI()
courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]
@app.get("/courses")
def all_coures():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

# lọc khóa học bằng query



@app.get(" /courses/search")
def get_search(
    mode:Optional[str] = None,
    category:Optional[str] = None
):
    result = courses
    # lọc theo mode 
    if mode:
        result = [course for course in result
                  if course["mode"].lower() == mode.lower()]
    # lọc theo category
    if category is not None:
        result = [course for course in result
                  if course["category"].lower() == category.lower()]
    return {
        "message" : "tìm kiếm thành công ",
        "data": result
    }

# lấy chi tiết khóa học
@app.get("/courses/{course_id}")
def get_courses(course_id : int):
    for course in courses:
        if course["id"] == course_id:
            return course
    return {
        "message": "Không tìm thấy sản phẩm"
    }