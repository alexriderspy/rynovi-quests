"""Day 71 · Where does data go

Personal data leaks into places nobody thinks about: logs, traces, eval sets. Under GDPR, Europe's data
protection law, you answer for every copy. quests/day71/workspace/ is a small project folder.
Find the leaks, then fix them.

Run `python quest.py 71` after each TODO.
"""
import re  # noqa: F401
from pathlib import Path

PATTERNS = {
    "ssn": r"(?<!\d)\d{3}-\d{2}-\d{4}(?!\d)",
    "card": r"(?<!\d)\d{4}[ -]?\d{4}[ -]?\d{4}[ -]?\d{4}(?!\d)",
    "phone": r"(?<!\d)(?:\+1[ -]?)?\d{3}[ -]?\d{3}[ -]?\d{4}(?!\d)",
    "email": r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+",
}


def find_pii(text: str) -> list[str]:
    """TODO 71.1 · Which kinds of personal data (keys of PATTERNS) appear in the text, sorted."""
    raise NotImplementedError


def scan(folder: Path) -> dict[str, list[str]]:
    """TODO 71.2 · For every file under folder (recursively), the kinds of PII it contains.
    Return {path relative to folder, with forward slashes: sorted kinds} for files that have any, sorted by path."""
    raise NotImplementedError


def clean(folder: Path) -> int:
    """TODO 71.3 · Rewrite every file that has PII, replacing each match with "[<KIND>]" (e.g. "[EMAIL]").
    Do email before phone: an address like 2125550188@example.com would become [PHONE]@example.com, which
    still gives part of it away. Return how many files you changed. Afterwards scan(folder) must be {}."""
    raise NotImplementedError
