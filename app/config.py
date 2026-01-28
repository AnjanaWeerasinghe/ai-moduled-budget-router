"""
Model registry and configuration.
"""

MODELS = {
    "cheap": {"cost": 0.002, "max_tokens": 512},
    "mid": {"cost": 0.01, "max_tokens": 1024},
    "expensive": {"cost": 0.03, "max_tokens": 2048}
}

DAILY_BUDGET = 10.0
