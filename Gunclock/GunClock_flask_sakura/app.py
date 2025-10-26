# -*- coding: utf-8 -*-
from flask import Flask, render_template
app = Flask(__name__, static_folder="static", template_folder="templates")

# ASCII art of gunman (use plain ASCII)
gunman = [
    "   __  ",
    " _|__|_",
    "b (@@) ",
    " V|--|>",
    "  //T| "
]

@app.route("/")
def index():
    return render_template("index.html", gunman=gunman)

def __index():
    return 'Content-Type: text/html\n\n' + render_template("index.html", gunman=gunman)


if __name__ == "__main__":
    app.run(debug=True)
