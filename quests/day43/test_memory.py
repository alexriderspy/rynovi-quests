from quests.day43.memory import MemoryStore


def test_43_1_remember_replace_forget():
    m = MemoryStore()
    m.remember("emma", "city", "Paris")
    m.remember("emma", "city", "Berlin")
    assert m.get("emma", "city") == "Berlin"
    m.forget("emma", "city")
    assert m.get("emma", "city") is None
    m.forget("emma", "nothing")


def test_43_2_recall_relevant_only():
    m = MemoryStore()
    m.remember("emma", "employer", "Forkful")
    m.remember("emma", "preference", "python over java")
    m.remember("emma", "city", "Paris")
    m.remember("noah", "preference", "python")
    assert m.recall("emma", "which python course should I take") == ["preference: python over java"]
    assert m.recall("emma", "jobs near paris for forkful people", k=5) == ["employer: Forkful", "city: Paris"]
    assert m.recall("emma", "tell me a joke") == []


def test_43_3_extract_facts():
    m = MemoryStore()
    found = m.extract("leo", "Hi! My name is Leo Martin. I live in Paris, and I prefer short videos.")
    assert found == [("name", "Leo Martin"), ("city", "Paris"), ("preference", "short videos")]
    assert m.get("leo", "city") == "Paris"
    assert m.extract("leo", "What's the weather?") == []


def test_43_3_newer_facts_win():
    m = MemoryStore()
    m.extract("leo", "I work at Brightcart.")
    m.extract("leo", "Big news, I work at Paylane now")
    assert m.get("leo", "employer") == "Paylane now"
