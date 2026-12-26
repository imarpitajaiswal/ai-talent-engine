import math

KEYS = ("technical_depth", "communication", "problem_solving")

def validate_scores(data):
    scores = {}
    for key in KEYS:
        value = data[key]
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not 0 <= value <= 10:
            raise ValueError("Invalid evaluation score")
        scores[key] = float(value)
    return scores

def aggregate_scores(evaluations):
    if not evaluations:
        raise ValueError("No evaluated answers")
    validated = [validate_scores(item) for item in evaluations]
    return {key: round(sum(item[key] for item in validated)/len(validated), 2) for key in KEYS}
