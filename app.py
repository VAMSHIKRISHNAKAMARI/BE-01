from flask import Flask,jsonify

app = Flask(__name__)
@app.route("/")
def home():
    return jsonify({
        "message": "Hello Backend!"
    })
@app.route("/about")
def about():
    return jsonify({
        "name": "Vamshi Krishna",
        "college": "CMR Engineering College",
        "branch": "CSE AI & ML",
        "year": 3
    })
if __name__ == "__main__":
    app.run(debug=True)