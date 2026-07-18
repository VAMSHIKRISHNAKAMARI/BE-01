from flask import Flask, jsonify, request
from database import create_table, get_connection

app = Flask(__name__)
create_table()
# Temporary in-memory database


@app.route("/")
def home():
    return jsonify({
        "message": "Student Management API is Running"
    })

# CREATE Student
@app.route("/students", methods=["POST"])
def add_student():
    data = request.json

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, age, college) VALUES (?, ?, ?)",
        (data["name"], data["age"], data["college"])
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Student Added Successfully"
    }), 201

# READ All Students
@app.route("/students", methods=["GET"])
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
@app.route("/students/<int:id>", methods=["GET"])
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
@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    data = request.json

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

    return jsonify({
        "message": "Student Updated Successfully"
    })
# DELETE Student
@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students WHERE id = ?", (id,))
    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"message": "Student Not Found"}), 404

    conn.close()

    return jsonify({
        "message": "Student Deleted Successfully"
    })
if __name__ == "__main__":
    app.run(debug=True)