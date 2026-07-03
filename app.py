from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import crud
from models import Student

app = FastAPI()

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request):

    students = crud.get_students()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "students": students
        }
    )


@app.get("/add")
def add_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="add.html",
        context={}
    )


@app.post("/add")
def add_student(
    name: str = Form(...),
    email: str = Form(...),
    course: str = Form(...)
):

    student = Student(
        name=name,
        email=email,
        course=course
    )

    crud.add_student(student)

    return RedirectResponse(
        url="/",
        status_code=303
    )


@app.get("/edit/{student_id}")
def edit_page(request: Request, student_id: int):

    student = crud.get_student(student_id)

    return templates.TemplateResponse(
        request=request,
        name="edit.html",
        context={
            "student": student
        }
    )


@app.post("/edit/{student_id}")
def edit_student(
    student_id: int,
    name: str = Form(...),
    email: str = Form(...),
    course: str = Form(...)
):

    student = Student(
        name=name,
        email=email,
        course=course
    )

    crud.update_student(student_id, student)

    return RedirectResponse(
        url="/",
        status_code=303
    )


@app.get("/delete/{student_id}")
def delete_student(student_id: int):

    crud.delete_student(student_id)

    return RedirectResponse(
        url="/",
        status_code=303
    )