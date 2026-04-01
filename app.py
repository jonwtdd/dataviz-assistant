import os
from flask import Flask, request, jsonify, render_template
from chain import get_sql_and_data
from viz import suggest_chart, generate_chart
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/query", methods=["POST"])
def query():
    data = request.get_json()
    question = data.get("question", "").strip()

    if not question:
        return jsonify({"error": "No question provided"}), 400

    try:
        sql, df = get_sql_and_data(question)

        if df.empty:
            return jsonify({"error": "Query returned no results"}), 200

        config = suggest_chart(question, list(df.columns))
        img_b64 = generate_chart(df, config)

        return jsonify({
            "sql": sql,
            "chart": img_b64,
            "title": config.get("TITLE", "Results"),
            "rows": df.to_dict(orient="records"),
            "columns": list(df.columns)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0",debug=True, port=5001)
