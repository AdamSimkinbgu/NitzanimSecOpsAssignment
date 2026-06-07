from flask import Flask
import os
import re

app = Flask(__name__)
SAVE_DIR = "/data/students"

@app.route("/")
def homepage():
   # return "Hello, Docker!"
   return '''
          <form method="POST" action="/students/alice">
            <button type="submit">Create alice</button>
          </form>
      '''

@app.route("/students/<student_name>", methods=["POST"])
def create_student(student_name):
   if not re.fullmatch(r"[A-Za-z0-9_-]+", student_name):
      return {"error": "invalid name"}, 400
   os.makedirs(SAVE_DIR, exist_ok=True)
   file_path = os.path.join(SAVE_DIR, f"{student_name}.txt")                                                              
   with open(file_path, "w") as f:
      f.write(student_name)
   return {"created": student_name}, 201

if __name__ == "__main__":
   app.run(host="0.0.0.0", port=5000)

