<<<<<<< HEAD
from llm_engine import analyze_code_with_ai


def validate_practice(code: str, problem: str = None) -> dict:
    """
    Validates student practice code using AI analysis.
    Returns structured feedback for frontend usage.
    """

    # Call AI analysis
    analysis = analyze_code_with_ai(code, problem)

    # Safety check (if AI returns unexpected format)
    if not isinstance(analysis, dict):
        return {
            "status": "incorrect",
            "message": "AI returned unexpected response format.",
            "explanation": "Unable to analyze the code properly.",
            "detailed_analysis": {}
        }

    # Determine correctness safely
    has_error = analysis.get("has_error", True)

    status = "correct" if has_error is False else "incorrect"

    # Choose appropriate message
    if status == "correct":
        message = analysis.get(
            "what_you_did_right",
            "Good job! Your solution looks correct."
        )
    else:
        message = analysis.get(
            "hint",
            "There seems to be an issue in your logic or syntax."
        )

    return {
        "status": status,
        "message": message,
        "explanation": analysis.get(
            "concept_explanation",
            "Understanding the core concept will help improve your solution."
        ),
        "detailed_analysis": analysis
=======
from llm_engine import analyze_code_with_ai


def validate_practice(code: str, problem: str = None) -> dict:
    """
    Validates student practice code using AI analysis.
    Returns structured feedback for frontend usage.
    """

    # Call AI analysis
    analysis = analyze_code_with_ai(code, problem)

    # Safety check (if AI returns unexpected format)
    if not isinstance(analysis, dict):
        return {
            "status": "incorrect",
            "message": "AI returned unexpected response format.",
            "explanation": "Unable to analyze the code properly.",
            "detailed_analysis": {}
        }

    # Determine correctness safely
    has_error = analysis.get("has_error", True)

    status = "correct" if has_error is False else "incorrect"

    # Choose appropriate message
    if status == "correct":
        message = analysis.get(
            "what_you_did_right",
            "Good job! Your solution looks correct."
        )
    else:
        message = analysis.get(
            "hint",
            "There seems to be an issue in your logic or syntax."
        )

    return {
        "status": status,
        "message": message,
        "explanation": analysis.get(
            "concept_explanation",
            "Understanding the core concept will help improve your solution."
        ),
        "detailed_analysis": analysis
>>>>>>> cab66271f41ffd41f9bc00ff9da8df226744524b
    }