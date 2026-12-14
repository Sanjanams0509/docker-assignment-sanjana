from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    name = os.getenv("STUDENT_NAME", "Student")
    return f"Hello {name}, this is my first custom Docker image! Please view    it in browser"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
