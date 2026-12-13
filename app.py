from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        name = request.form["name"]
        source = request.form["source"]
        destination = request.form["destination"]
        date = request.form["date"]

        message = f"Congratulations {name}! Your flight from {source} to {destination} on {date} is booked."

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
