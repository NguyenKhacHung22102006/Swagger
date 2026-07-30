from fastapi import FastAPI, HTTPException, Query
from typing import List, Optional

app = FastAPI()

students = [
    {"id": 1, "name": "Hung", "age": 20},
    {"id": 2, "name": "An", "age": 22},
    {"id": 3, "name": "Binh", "age": 19},
    {"id": 4, "name": "hung", "age": 21},
]


@app.get("/students")
def get_students():
    return students


@app.get("/students/{student_id}")
def get_student_by_id(student_id: int):
    for s in students:
        if s["id"] == student_id:
            return s
    raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên")


#  không phân biệt hoa thường
@app.get("/students/search")
def search_students(q: str):
    result = [s for s in students if q.lower() in s["name"].lower()]
    
    if not result:
        raise HTTPException(status_code=404, detail="Không tìm thấy")
    
    return result

# lọc theo tuổi <= max_age
@app.get("/students/filter")
def filter_students(max_age: int = Query(..., gt=0)):
    result = [s for s in students if s["age"] <= max_age]
    
    if not result:
        raise HTTPException(status_code=404, detail="Không có dữ liệu")
    
    return result