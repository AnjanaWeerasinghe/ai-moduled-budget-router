"""
Budget manager - global spending tracker.
"""
import time
from app.config import DAILY_BUDGET


class BudgetManager:
    def __init__(self, daily_budget):
        self.daily_budget = daily_budget
        self.spent = 0.0
        self.last_reset = time.time()

    def remaining(self):
        """Get remaining budget."""
        self._check_reset()
        return self.daily_budget - self.spent

    def record(self, cost):
        """Record spending."""
        self.spent += cost

    def _check_reset(self):
        """Reset budget daily."""
        if time.time() - self.last_reset > 86400:  # 24 hours
            self.spent = 0.0
            self.last_reset = time.time()


# Global budget manager instance
budget_manager = BudgetManager(DAILY_BUDGET)
