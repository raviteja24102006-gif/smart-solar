from flask import Flask, render_template, request, jsonify
from database import init_db, query_all
from recommender import recommend

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-for-production"

@app.context_processor
def helpers():
    return {"year": 2026}

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/solar-basics")
def solar_basics():
    return render_template("solar_basics.html")

@app.route("/companies")
def companies():
    return render_template("companies.html", companies=query_all("SELECT * FROM companies ORDER BY name"))

@app.route("/subsidies")
def subsidies():
    return render_template("subsidies.html", subsidies=query_all("SELECT * FROM subsidies ORDER BY state"))

@app.route("/recommendation")
def recommendation():
    return render_template("recommendation.html")

@app.route("/api/recommend", methods=["POST"])
def api_recommend():
    data = request.get_json(force=True)
    try:
        return jsonify(recommend(data))
    except (ValueError, TypeError) as exc:
        return jsonify({"error": str(exc)}), 400

@app.route("/panel-types")
def panel_types():
    return render_template("panel_types.html")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
