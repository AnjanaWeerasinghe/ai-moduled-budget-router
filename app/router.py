"""
Routing policy engine - the core intelligence.
"""
from app.analyzer import extract_features
from app.classifier import classify_difficulty
from app.budget import budget_manager
from app.models import call_model
from app.quality import low_quality
from app.config import MODELS


def select_model(difficulty, remaining_budget):
    """Select optimal model based on difficulty and budget."""
    if difficulty == "hard" and remaining_budget > 2:
        return "expensive"
    if difficulty == "medium":
        return "mid"
    return "cheap"


def route_request(prompt):
    """Route a prompt to the optimal model with quality escalation."""
    # Step 1: Analyze prompt
    features = extract_features(prompt)
    
    # Step 2: Classify difficulty
    difficulty = classify_difficulty(features)
    
    # Step 3: Select model based on difficulty + budget
    model = select_model(difficulty, budget_manager.remaining())
    
    # Step 4: Call model
    response, cost = call_model(model, prompt)
    
    # Step 5: Quality check with escalation
    escalated = False
    if low_quality(response) and model != "expensive":
        escalated = True
        model = "mid" if model == "cheap" else "expensive"
        response, cost = call_model(model, prompt)
    
    # Step 6: Record cost
    budget_manager.record(cost)
    
    return {
        "difficulty": difficulty,
        "model": model,
        "cost": cost,
        "escalated": escalated,
        "remaining_budget": round(budget_manager.remaining(), 2),
        "response": response
    }
