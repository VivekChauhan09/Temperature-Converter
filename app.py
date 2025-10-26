from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def convert_temperature(value, unit_from):
    try:
        value = float(value)
        if unit_from == "C":
            c = value
            f = (c * 9/5) + 32
            k = c + 273.15
        elif unit_from == "F":
            f = value
            c = (f - 32) * 5/9
            k = c + 273.15
        elif unit_from == "K":
            k = value
            c = k - 273.15
            f = (c * 9/5) + 32
        return {"c": round(c, 2), "f": round(f, 2), "k": round(k, 2)}
    except:
        return {"error": "Invalid input"}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/convert", methods=["POST"])
def convert():
    data = request.get_json()
    value = data.get("value")
    unit = data.get("unit")
    result = convert_temperature(value, unit)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
