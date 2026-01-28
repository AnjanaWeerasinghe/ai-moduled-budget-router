"""
Prompt analysis - convert text to numeric features.
"""

def extract_features(prompt: str):
    """Extract features from prompt for classification."""
    return {
        "length": len(prompt.split()),
        "has_code": "def " in prompt or "{" in prompt,
        "has_reasoning": any(k in prompt.lower() for k in ["why", "analyze", "explain"]),
        "question_marks": prompt.count("?")
    }
