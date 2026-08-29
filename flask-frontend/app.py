from flask import Flask, render_template, request, redirect
import requests
import os
app = Flask(__name__)


API=os.getenv("API_URL","http://localhost:3000")

@app.route("/")
def home():
    students = requests.get(f"{API}/students").json()
    return render_template("index.html", students=students)

@app.route("/add", methods=["POST"])
def add():

    data = {
        "name": request.form["name"],
        "course": request.form["course"]
    }

    requests.post(f"{API}/students", json=data)

    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
