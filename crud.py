from database import get_connection


def get_students():

    conn = get_connection()

    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()
    conn.close()

    return students


def get_student(student_id):

    conn = get_connection()

    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM students WHERE id=%s",
        (student_id,)
    )

    student = cursor.fetchone()

    cursor.close()
    conn.close()

    return student


def add_student(student):

    conn = get_connection()

    cursor = conn.cursor()

    query = """
    INSERT INTO students(name,email,course)
    VALUES(%s,%s,%s)
    """

    values = (
        student.name,
        student.email,
        student.course
    )

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()


def update_student(student_id, student):

    conn = get_connection()

    cursor = conn.cursor()

    query = """
    UPDATE students
    SET name=%s,
        email=%s,
        course=%s
    WHERE id=%s
    """

    values = (
        student.name,
        student.email,
        student.course,
        student_id
    )

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()


def delete_student(student_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=%s",
        (student_id,)
    )

    conn.commit()

    cursor.close()
    conn.close()