from flask import Flask
import os

app = Flask(__name__)
SAVE_DIR = "/data/students"

@app.route("/students", methods=["GET"])
def list_students():
   if not os.path.isdir(SAVE_DIR):
      return {"students": []}, 200
   names = os.listdir(SAVE_DIR)
   students = [os.path.splitext(f)[0] for f in names if f.endswith(".txt")]
   return {"students": students}, 200

if __name__ == "__main__":
   app.run(host="0.0.0.0", port=5000)
