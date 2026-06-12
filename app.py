import os
from flask import Flask, render_template, request

app = Flask(__name__)

def parse_number(value):
    try:
        value = value.replace(",", ".")
        return float(value)
    except:
        return None

@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    result = None

    a = b = c = ""

    if request.method == "POST":
        a = request.form.get("a", "")
        b = request.form.get("b", "")
        c = request.form.get("c", "")

        a_num = parse_number(a)
        b_num = parse_number(b)
        c_num = parse_number(c)

        if a_num is None or b_num is None or c_num is None:
            error = "Wszystkie wartości muszą być liczbami!"
        elif a_num == 0:
            error = "To nie jest równanie kwadratowe (a ≠ 0)!"
        else:
            delta = b_num**2 - 4*a_num*c_num

            if delta > 0:
                x1 = (-b_num - delta**0.5) / (2*a_num)
                x2 = (-b_num + delta**0.5) / (2*a_num)
            elif delta == 0:
                x1 = x2 = -b_num / (2*a_num)
            else:
                x1 = x2 = None

            result = {
                "a": a_num,
                "b": b_num,
                "c": c_num,
                "delta": delta,
                "x1": x1,
                "x2": x2
            }

    return render_template("form.html", error=error, result=result, a=a, b=b, c=c)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)