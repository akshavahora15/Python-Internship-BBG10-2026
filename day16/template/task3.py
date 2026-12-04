from flask import Flask, render_template

app = Flask(__name__)

@app.route("/profile")
def profile():
    return render_template(
        "profile.html",
        name="Safura",
        age=20,
        languages=["Python", "Java", "C++"]
    )

if __name__ == "__main__":
    app.run(debug=True)