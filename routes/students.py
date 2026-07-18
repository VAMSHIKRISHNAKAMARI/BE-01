from flask import Blueprint, jsonify, request
from database import get_connection

students_bp = Blueprint("students", __name__)


# CREATE Student
@students_bp.route("/students", methods=["POST"])
def add_student():
    data = request.json

    if not data:
        return jsonify({"message": "Request body is required"}), 400

    if "name" not in data or "age" not in data or "college" not in data:
        return jsonify({"message": "name, age and college are required"}), 400

    if not data["name"].strip():
        return jsonify({"message": "Name cannot be empty"}), 400

    if not data["college"].strip():
        return jsonify({"message": "College cannot be empty"}), 400

    if not isinstance(data["age"], int) or data["age"] <= 0:
        return jsonify({"message": "Age must be a positive integer"}), 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, age, college) VALUES (?, ?, ?)",
        (data["name"], data["age"], data["college"])
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Student Added Successfully"}), 201


# READ All Students
@students_bp.route("/students", methods=["GET"])
def get_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    conn.close()

    students = []

    for row in rows:
        students.append({
            "id": row["id"],
            "name": row["name"],
            "age": row["age"],
            "college": row["college"]
        })

    return jsonify(students)


# READ One Student
@students_bp.route("/students/<int:id>", methods=["GET"])
def get_student(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students WHERE id = ?", (id,))
    row = cursor.fetchone()

    conn.close()

    if row is None:
        return jsonify({"message": "Student Not Found"}), 404

    return jsonify({
        "id": row["id"],
        "name": row["name"],
        "age": row["age"],
        "college": row["college"]
    })


# UPDATE Student
@students_bp.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    data = request.json

    if not data:
        return jsonify({"message": "Request body is required"}), 400

    if "name" not in data or "age" not in data or "college" not in data:
        return jsonify({"message": "name, age and college are required"}), 400

    if not data["name"].strip():
        return jsonify({"message": "Name cannot be empty"}), 400

    if not data["college"].strip():
        return jsonify({"message": "College cannot be empty"}), 400

    if not isinstance(data["age"], int) or data["age"] <= 0:
        return jsonify({"message": "Age must be a positive integer"}), 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE students
        SET name = ?, age = ?, college = ?
        WHERE id = ?
        """,
        (data["name"], data["age"], data["college"], id)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"message": "Student Not Found"}), 404

    conn.close()

    return jsonify({"message": "Student Updated Successfully"})


# DELETE Student
@students_bp.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students WHERE id = ?", (id,))
    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"message": "Student Not Found"}), 404

    conn.close()

    return jsonify({"message": "Student Deleted Successfully"})