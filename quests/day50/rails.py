"""Day 50 · Rails

Guardrails are plain code around the model: what goes in, what comes out, and how far a run can go.
Today: keep personal data out of prompts and logs, stop runaway agents, and check drafts
before they reach a customer.

Run `python quest.py 50` after each TODO.
"""
import re  # noqa: F401


def redact(text: str) -> str:
    """TODO 50.1 · Replace personal data with placeholders:
      SSN      a US social security number: 3, 2 and 4 digits with hyphens (123-45-6789)       -> [SSN]
      card     16 digits, optionally in groups of 4 separated by spaces or hyphens             -> [CARD]
      phone    a US number: optional +1, then 3, 3 and 4 digits, optional spaces or hyphens    -> [PHONE]
      email    something@something.something                                                   -> [EMAIL]
    Do email before phone. Some addresses are a phone number, like 2125550142@example.com, and the phone
    rule would turn that into [PHONE]@example.com, which the email rule no longer recognises."""
    raise NotImplementedError


class BudgetExceeded(Exception):
    pass


class Budget:
    def __init__(self, max_steps: int = 10, max_cost_usd: float = 0.5):
        self.max_steps, self.max_cost_usd = max_steps, max_cost_usd
        self.steps, self.cost_usd = 0, 0.0

    def charge(self, cost_usd: float) -> None:
        """TODO 50.2 · Count one step and add its cost. If that takes steps over max_steps or cost over
        max_cost_usd, raise BudgetExceeded with a message saying which limit was hit ("steps" or "cost")."""
        raise NotImplementedError


BLOCKED_PHRASES = ["guarantee", "100% refund", "legal advice", "we promise"]


def check_draft(draft: str) -> list[str]:
    """TODO 50.3 · Problems with a draft reply before it goes to a customer:
      "contains personal data"   if redact() would change it
      "promises: <phrase>"       for each BLOCKED_PHRASES phrase in it (ignore case), in list order
    A clean draft gives []."""
    raise NotImplementedError
