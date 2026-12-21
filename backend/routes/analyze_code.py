<<<<<<< HEAD
from flask import Blueprint, request, jsonify
from llm_engine import analyze_code_with_ai

analyze_code_bp = Blueprint("analyze_code", __name__)

@analyze_code_bp.route("/", methods=["POST"])
def analyze_code():
    data = request.get_json()

    if not data or "code" not in data:
        return jsonify({"analysis": "No code provided."})

    try:
        # Call AI function
        analysis = analyze_code_with_ai(data["code"])

        # Get concept and explanation safely
        concept = analysis.get("concept", "")
        explanation = analysis.get("explanation", "")

        # Force string (important safety)
        concept = str(concept)
        explanation = str(explanation)

        # Return structured JSON (for your JS)
        return jsonify({
            "concept": concept,
            "explanation": explanation
        })

    except Exception as e:
        print("SERVER ERROR:", e)
        return jsonify({
            "concept": "Server error occurred.",
            "explanation": "Please check backend logs."
=======
from flask import Blueprint, request, jsonify
from llm_engine import analyze_code_with_ai

analyze_code_bp = Blueprint("analyze_code", __name__)

@analyze_code_bp.route("/", methods=["POST"])
def analyze_code():
    data = request.get_json()

    if not data or "code" not in data:
        return jsonify({"analysis": "No code provided."})

    try:
        # Call AI function
        analysis = analyze_code_with_ai(data["code"])

        # Get concept and explanation safely
        concept = analysis.get("concept", "")
        explanation = analysis.get("explanation", "")

        # Force string (important safety)
        concept = str(concept)
        explanation = str(explanation)

        # Return structured JSON (for your JS)
        return jsonify({
            "concept": concept,
            "explanation": explanation
        })

    except Exception as e:
        print("SERVER ERROR:", e)
        return jsonify({
            "concept": "Server error occurred.",
            "explanation": "Please check backend logs."
>>>>>>> cab66271f41ffd41f9bc00ff9da8df226744524b
        })