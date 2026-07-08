from fastapi import FastAPI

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
def get_courses():
    return {
        f"message": "Lay danh sach khoa hoc thanh cong", "data": courses
    }

@app.get('/courses/search')
def search_courses(mode: str=None, category: str=None):
    print(mode, category)
    if not mode and not category:
        return {
        f"message": "Lay danh sach khoa hoc thanh cong", "data": courses
    }
    if mode:
        course_mode = []
        for value in courses:
            if value["mode"] == mode:
                course_mode.append(value)
        return {f"message": "Lay danh sach khoa hoc thanh cong", "data": course_mode}
    if category:
        course_category = []
        for value in category:
            if value["category"] == category:
                course_category.append(value)
        return {f"message": "Lay danh sach khoa hoc thanh cong", "data": course_category}