import os
import json
import re
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def analyze_code_with_ai(code: str, problem: str = None) -> dict:

    if not problem:
        problem = "Analyze this code carefully."

    messages = [
        {
            "role": "system",
            "content": """
You are an expert programming teacher.

IMPORTANT:
- Always return VALID JSON.
- Never return text outside JSON.
- Never repeat JSON inside explanation.
- Never use curly braces {} inside field values.
- Never nest JSON inside concept or explanation strings.

JSON format:

{
  "concept": "Very detailed beginner-friendly concept explanation (minimum 30 lines).",
  "explanation": "Clear step-by-step explanation of the code (minimum 50 lines)."
}

Rules:
- Use simple English.
- Keep explanation structured and clean.
- Do not shorten the content.
- Do not use { or } characters inside concept or explanation values.
- Use numbered lists and plain text only inside the values.
Return JSON only. No markdown. No code blocks. No backticks.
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
    return safe_json_parse(result)


def extract_json_block(text: str) -> str:

    text = re.sub(r"(?:json)?", "", text).strip()
    text = text.replace("", "").strip()

    start = text.find("{")
    if start == -1:
        return text

    depth = 0
    in_string = False
    escape_next = False
    end = start

    for i, ch in enumerate(text[start:], start=start):
        if escape_next:
            escape_next = False
            continue

        if ch == "\\" and in_string:
            escape_next = True
            continue

        if ch == '"' and not escape_next:
            in_string = not in_string
            continue

        if in_string:
            continue

        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                end = i
                break

    return text[start:end + 1]


def safe_json_parse(result: str) -> dict:
    try:
        parsed = json.loads(result)
        return {
            "concept": parsed.get("concept", "").strip(),
            "explanation": parsed.get("explanation", "").strip()
        }
    except Exception:
        pass

    try:
        extracted = extract_json_block(result)
        parsed = json.loads(extracted)
        return {
            "concept": parsed.get("concept", "").strip(),
            "explanation": parsed.get("explanation", "").strip()
        }
    except Exception:
        pass

    try:
        concept_match = re.search(
            r'"concept"\s*:\s*"((?:[^"\\]|\\.)*)"', result, re.DOTALL
        )
        explanation_match = re.search(
            r'"explanation"\s*:\s*"((?:[^"\\]|\\.)*)"', result, re.DOTALL
        )

        concept_val = concept_match.group(1).replace("\\n", "\n").replace('\\"', '"') if concept_match else ""
        explanation_val = explanation_match.group(1).replace("\\n", "\n").replace('\\"', '"') if explanation_match else ""

        if concept_val or explanation_val:
            return {
                "concept": concept_val.strip(),
                "explanation": explanation_val.strip()
            }
    except Exception:
        pass

    return {
        "concept": "The AI response could not be parsed correctly. Please try again.",
        "explanation": result.strip()
    }


def call_ai(messages):

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages,
        temperature=0.3,
        max_tokens=4000
    )

    return response.choices[0].message.content