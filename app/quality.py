"""
Quality validation - prevents silent degradation.
"""

def low_quality(response):
    """Check if response quality is too low."""
    return len(response.split()) < 25
