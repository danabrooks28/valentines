from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def letter():
    return render_template("letter.html")

@app.route("/poem")
def poem():
    return render_template("poem.html")

@app.route("/yes")
def yes():
    return render_template("yes.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
