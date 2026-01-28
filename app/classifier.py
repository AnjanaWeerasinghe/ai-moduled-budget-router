"""
Difficulty classifier - rule-based MVP.
Replace later with ML classifier.
"""

def classify_difficulty(features):
    """Classify prompt difficulty based on features."""
    score = 0
    score += features["length"] > 80
    score += features["has_code"]
    score += features["has_reasoning"]
    score += features["question_marks"] > 1

    if score <= 1:
        return "easy"
    if score == 2:
        return "medium"
    return "hard"
