import json
import urllib.request

DEFAULT_ENDPOINT = "https://dummyjson.com"


def fetch_student_scores(api_url=DEFAULT_ENDPOINT):
    """
    Fetches student records from a REST API.
    Uses DummyJSON user data mapped to realistic exam scores so the endpoint works out-of-the-box.
    """
    req = urllib.request.Request(api_url, headers={"User-Agent": "ScorePulseViz/1.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        payload = json.loads(resp.read().decode("utf-8"))

    records = []
    for user in payload.get("users", []):
        first_name = user.get("firstName", "Student")
        # Derive a deterministic score between 65 and 98 from user attributes
        raw_score = 65 + (user.get("id", 1) * 7 + int(user.get("age", 20))) % 34
        records.append({"student": first_name, "score": raw_score})

    return records


def compute_summary(records):
    if not records:
        return {"average": 0.0, "highest": None, "lowest": None}

    scores = [r["score"] for r in records]
    return {
        "average": sum(scores) / len(scores),
        "highest": max(records, key=lambda x: x["score"]),
        "lowest": min(records, key=lambda x: x["score"]),
    }
