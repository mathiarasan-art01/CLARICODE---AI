<<<<<<< HEAD
import json
from llm_engine import call_ai


def analyze_code_with_ai(code: str, problem: str = None) -> dict:
    """
    Analyzes code using AI and returns structured JSON.
    Compatible with analyze_code.py (brief response format).
    """

    if not problem:
        problem = "Analyze this code carefully."

    messages = [
        {
            "role": "system",
            "content": """
You are an expert programming mentor.

Return STRICT JSON in this format:

{
  "concept_explanation": "Explain the main concept clearly and briefly.",
  "hint": "Explain the error briefly and how to fix it."
}

Return JSON only. No extra text.
"""
        },
        {
            "role": "user",
            "content": f"""
Problem:
{problem}

Code:
{code}
"""
        }
    ]

    result = call_ai(messages)

    # Try to convert AI response to dictionary
    try:
        parsed = json.loads(result)
        return parsed

    except Exception:
        # Fallback if AI returns invalid JSON
        return {
            "concept_explanation": "AI returned unexpected format.",
            "hint": result
=======
import json
from llm_engine import call_ai


def analyze_code_with_ai(code: str, problem: str = None) -> dict:
    """
    Analyzes code using AI and returns structured JSON.
    Compatible with analyze_code.py (brief response format).
    """

    if not problem:
        problem = "Analyze this code carefully."

    messages = [
        {
            "role": "system",
            "content": """
You are an expert programming mentor.

Return STRICT JSON in this format:

{
  "concept_explanation": "Explain the main concept clearly and briefly.",
  "hint": "Explain the error briefly and how to fix it."
}

Return JSON only. No extra text.
"""
        },
        {
            "role": "user",
            "content": f"""
Problem:
{problem}

Code:
{code}
"""
        }
    ]

    result = call_ai(messages)

    # Try to convert AI response to dictionary
    try:
        parsed = json.loads(result)
        return parsed

    except Exception:
        # Fallback if AI returns invalid JSON
        return {
            "concept_explanation": "AI returned unexpected format.",
            "hint": result
>>>>>>> cab66271f41ffd41f9bc00ff9da8df226744524b
        }