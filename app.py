from flask import Flask, render_template, request, redirect
from models import Business, BusinessDirectory

app = Flask(__name__)

directory = BusinessDirectory()

@app.route("/")
def home():
    businesses = directory.get_all_businesses()
    recent = directory.get_recent_businesses()
    return render_template("index.html", businesses=businesses, recent=recent)
@app.route("/add", methods=["GET", "POST"])

def add_business():
    if request.method == "POST":
        name = request.form["name"]
        category = request.form["category"]
        location = request.form["location"]
        new_business = Business(name, category, location)
        directory.add_business(new_business)

        return redirect("/")
    return render_template("add.html")

if __name__ == "__main__":
    app.run(debug=True)
