from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="Bai Tập thực hành 01",
    version="1.0.0"
)

class CoursesSchema(BaseModel):
    code: str
    name: str = Field(..., min_length=1)
    duration: int = Field(..., gt=0)
    fee: int = Field(..., ge=0)

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

@app.post("/courses", tags=["Courses"])
def add_course(course: CoursesSchema):
    for item in courses:
        if item.get("code") == course.code:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Đã tồn tại mã khóa học này rồi!"
            )
        
    new_course = {
        "id": len(courses) + 1,
        "code": course.code,
        "name": course.name,
        "duration": course.duration,
        "fee": course.fee
    }
    courses.append(new_course)
    return {"status_code": 201, "message": "Thêm thành công", "data": new_course}

@app.get("/courses/search", tags=["Courses"])
def search_courses(
    keyword: str | None = None,
    max_fee: float = float("inf"),
    min_fee: int = 0
):
    result = courses
    if keyword:
        k = keyword.lower()
        result = [c for c in result if k in c.get("name", "").lower() or k in c.get("code", "").lower()]
    
    result = [c for c in result if min_fee <= c.get("fee", 0) <= max_fee]
    return result

@app.get("/courses", tags=['Courses'])
def get_all_courses():
    return {"status_code": 200, "data": courses}

@app.get("/courses/{course_code}", tags=["Courses"])
def get_course_by_id(course_code: str):
    course = next((c for c in courses if c.get("code") == course_code), None)
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
    return {"status_code": 200, "data": course}

@app.put("/courses/{course_code}", tags=["Courses"])
def update_course(course_code: str, payload: CoursesSchema):
    course = next((c for c in courses if c.get("code") == course_code), None)
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
    
    course.update(payload.dict())
    return {"status_code": 200, "message": "Cập nhật thành công", "data": course}

@app.delete("/courses/{course_code}", tags=["Courses"])
def delete_course(course_code: str):
    course = next((c for c in courses if c.get("code") == course_code), None)
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
    
    courses.remove(course)
    return {"status_code": 200, "message": "Xóa thành công", "data": course}