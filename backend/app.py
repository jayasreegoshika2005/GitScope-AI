from flask import Flask, jsonify, request
from flask_cors import CORS

from learning_recommender import analyze_github


app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "message": "GitScope AI Backend is running"
    })


@app.route("/api/analyze", methods=["POST"])
def analyze():

    try:
        data = request.get_json()

        username = data.get("username")
        target_role = data.get("target_role")

        if not username:
            return jsonify({
                "success": False,
                "error": "GitHub username is required"
            }), 400

        if not target_role:
            return jsonify({
                "success": False,
                "error": "Target career is required"
            }), 400

        print("\n===================================")
        print("GITHUB INTELLIGENCE AGENT")
        print("===================================")

        print("Username:", username)
        print("Target Role:", target_role)

        result = analyze_github(
            username,
            target_role
        )

        return jsonify(result)

    except Exception as error:

        print("\nERROR:", error)

        return jsonify({
            "success": False,
            "error": str(error)
        }), 500


if __name__ == "__main__":
    app.run(
        debug=True,
        port=5000
    )