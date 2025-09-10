# server.py
from flask import Flask, jsonify

app = Flask(__name__)

data = [
    {"name": "Aarav Sharma", "sclcls": "10th", "marks": [85, 78, 92, 88, 76]},
    {"name": "Riya Verma", "sclcls": "12th", "marks": [91, 84, 89, 95, 87]},
    {"name": "Kabir Singh", "sclcls": "11th", "marks": [67, 74, 81, 79, 72]},
    {"name": "Ananya Gupta", "sclcls": "9th", "marks": [93, 88, 96, 90, 85]},
    {"name": "Arjun Mehta", "sclcls": "10th", "marks": [56, 64, 70, 59, 61]},
    {"name": "Ishita Nair", "sclcls": "12th", "marks": [82, 79, 91, 87, 80]},
    {"name": "Rohan Das", "sclcls": "11th", "marks": [74, 68, 72, 77, 70]},
    {"name": "Simran Kaur", "sclcls": "10th", "marks": [89, 92, 85, 90, 88]},
    {"name": "Dev Patel", "sclcls": "9th", "marks": [65, 70, 68, 72, 66]},
    {"name": "Priya Malhotra", "sclcls": "12th", "marks": [95, 90, 94, 96, 92]}
]

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
