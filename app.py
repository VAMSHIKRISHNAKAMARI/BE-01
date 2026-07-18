from flask import Flask, jsonify
from flask_cors import CORS
from database import create_table
from routes.students import students_bp

app = Flask(__name__)

app.register_blueprint(students_bp)

create_table()


@app.route("/")
def home():
    return jsonify({
        "message": "Student Management API is Running"
    })


if __name__ == "__main__":
    app.run(debug=True)