import json
import re


def extract_entities(llm, query):
    """
    Extract and normalize clinical entities from user query.
    Returns dictionary with:
    - disease
    - drug1
    - drug2
    - risk_factor
    """

    prompt = f"""
    Extract clinical entities from the question below.

    Normalize to canonical medical concepts when possible.

    Rules:
    - diabetic → Diabetes
    - hypertensive → Hypertension
    - elderly or age > 60 → Age > 60
    - Return only known medical terms if present

    Return STRICT JSON format:

    {{
        "disease": "",
        "drug1": "",
        "drug2": "",
        "risk_factor": ""
    }}

    Question:
    {query}
    """

    response = llm.invoke(prompt)

    try:
        entities = json.loads(response.content)
    except:
        entities = {
            "disease": None,
            "drug1": None,
            "drug2": None,
            "risk_factor": None
        }

    # Normalize further using rule-based fallback
    entities = normalize_entities(entities, query)

    return entities


def normalize_entities(entities, query):
    """
    Apply rule-based normalization to ensure graph match.
    """

    # -----------------------------
    # Disease normalization
    # -----------------------------
    disease_mapping = {
        "diabetic": "Diabetes",
        "diabetic patient": "Diabetes",
        "diabetes": "Diabetes",
        "hypertensive": "Hypertension",
        "hypertension": "Hypertension"
    }

    if entities.get("disease"):
        disease_lower = entities["disease"].lower()
        if disease_lower in disease_mapping:
            entities["disease"] = disease_mapping[disease_lower]

    # -----------------------------
    # Age detection (risk factor)
    # -----------------------------
    age_match = re.search(r"(\d+)[- ]?year", query.lower())
    if age_match:
        age = int(age_match.group(1))
        if age >= 60:
            entities["risk_factor"] = "Age > 60"

    # -----------------------------
    # Clean empty strings
    # -----------------------------
    for key in entities:
        if entities[key] == "":
            entities[key] = None

    return entities
