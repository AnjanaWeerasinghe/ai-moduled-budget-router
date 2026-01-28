"""
Model abstraction layer.
Replace later with OpenAI, Mistral, or local models.
"""

def call_model(model, prompt):
    """Call the specified model and return response + cost."""
    if model == "cheap":
        return "Simple response", 0.01
    if model == "mid":
        return "Moderate reasoning response", 0.05
    return "High-quality detailed response", 0.2
