<<<<<<< HEAD
def format_practice_response(validation_data: dict) -> dict:

    if not isinstance(validation_data, dict):
        return {
            "error": True,
            "message": "Invalid validation response."
        }

    return {
        "status": validation_data.get("status", "incorrect"),
        "message": validation_data.get(
            "message",
            "Review your approach and try again."
        ),
        "explanation": validation_data.get(
            "explanation",
            "Understanding the concept is key."
        ),
        "detailed_analysis": validation_data.get("detailed_analysis", {})
=======
def format_practice_response(validation_data: dict) -> dict:

    if not isinstance(validation_data, dict):
        return {
            "error": True,
            "message": "Invalid validation response."
        }

    return {
        "status": validation_data.get("status", "incorrect"),
        "message": validation_data.get(
            "message",
            "Review your approach and try again."
        ),
        "explanation": validation_data.get(
            "explanation",
            "Understanding the concept is key."
        ),
        "detailed_analysis": validation_data.get("detailed_analysis", {})
>>>>>>> cab66271f41ffd41f9bc00ff9da8df226744524b
    }