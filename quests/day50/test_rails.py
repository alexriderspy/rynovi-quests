import pytest

from quests.day50.rails import Budget, BudgetExceeded, check_draft, redact


def test_50_1_redact():
    assert redact("SSN 123-45-6789, card 4242 4242 4242 4242") == "SSN [SSN], card [CARD]"
    assert redact("call +1 212-555-0142 or 2125550142") == "call [PHONE] or [PHONE]"
    assert redact("mail emma.s@example.co.uk now") == "mail [EMAIL] now"
    assert redact("mail 2125550142@example.com") == "mail [EMAIL]", "do email before phone"
    assert redact("card 4242424242424242") == "card [CARD]"
    assert redact("Order ORD-1042 costs $1200") == "Order ORD-1042 costs $1200"


def test_50_2_budget():
    b = Budget(max_steps=3, max_cost_usd=1)
    for _ in range(3):
        b.charge(0.01)
    with pytest.raises(BudgetExceeded, match="steps"):
        b.charge(0.01)
    b = Budget(max_steps=10, max_cost_usd=0.05)
    b.charge(0.03)
    with pytest.raises(BudgetExceeded, match="cost"):
        b.charge(0.025)


def test_50_3_check_drafts():
    assert check_draft("Sorry for the delay, your refund is being processed.") == []
    assert check_draft("We guarantee a 100% refund to emma@example.com") == [
        "contains personal data", "promises: guarantee", "promises: 100% refund"]
