import pytest
from pydantic import ValidationError

from quests.day02.job_board import JobPosting, parse_postings

GOOD = {"title": "ML Engineer Intern", "company": "Rynovi", "url": "https://rynovi.dev/jobs/1", "remote": True}

RAW = [
    {"title": "AI Engineer", "company": "Lumen Labs", "url": "https://jobs.example.com/1", "salary_usd": "120000", "remote": True},
    {"title": "  Data   Scientist ", "company": "Brightcart", "url": "https://jobs.example.com/2", "location": "London"},
    {"title": "ML Intern", "company": "Forkful", "url": "https://jobs.example.com/3", "salary_usd": -5000, "remote": True},
    {"title": "LLM Engineer", "company": "Paperlane", "url": "not-a-link", "remote": True},
    {"title": "Applied Scientist", "company": "Marketfold", "url": "https://jobs.example.com/5", "location": "Berlin", "salary_usd": 162500.0},
    {"title": "   ", "company": "Paylane", "url": "https://jobs.example.com/6", "remote": True},
    {"title": "Backend + AI", "company": "Pointwell", "url": "https://jobs.example.com/7"},
    {"title": "GenAI Developer", "company": "Deskmint", "url": "https://jobs.example.com/8", "remote": "yes"},
    {"title": "MLOps Engineer", "company": "Tidalbox", "url": "https://jobs.example.com/9", "location": "Berlin"},
    {"company": "Cabbly", "url": "https://jobs.example.com/10", "remote": True},
]


def test_2_1_fields_and_defaults():
    job = JobPosting(**GOOD)
    assert job.title == "ML Engineer Intern" and job.company == "Rynovi"
    assert str(job.url) == "https://rynovi.dev/jobs/1"
    assert job.salary_usd is None and job.remote is True


def test_2_1_salary_is_a_number():
    assert JobPosting(**GOOD, salary_usd="95000.5").salary_usd == 95000.5


def test_2_1_rejects_bad_salary_and_url():
    with pytest.raises(ValidationError):
        JobPosting(**GOOD | {"salary_usd": -1})
    with pytest.raises(ValidationError):
        JobPosting(**GOOD | {"url": "rynovi dot dev"})


def test_2_2_title_is_cleaned():
    assert JobPosting(**GOOD | {"title": "  ML   Engineer  "}).title == "ML Engineer"


def test_2_2_empty_title_rejected():
    with pytest.raises(ValidationError, match="title can't be empty"):
        JobPosting(**GOOD | {"title": "    "})


def test_2_3_onsite_needs_location():
    with pytest.raises(ValidationError, match="location is required"):
        JobPosting(**GOOD | {"remote": False})
    assert JobPosting(**GOOD | {"remote": False, "location": "Paris"}).location == "Paris"


def test_2_4_splits_good_and_bad():
    valid, errors = parse_postings(RAW)
    assert [j.company for j in valid] == ["Lumen Labs", "Brightcart", "Marketfold", "Deskmint", "Tidalbox"]
    assert len(errors) == 5


def test_2_4_error_format():
    _, errors = parse_postings(RAW)
    assert errors[0].startswith("record 2: salary_usd: ")
    assert errors[1].startswith("record 3: url: ")
    assert errors[2].startswith("record 5: title: ")
    assert errors[3].startswith("record 6: posting: ")
    assert errors[4].startswith("record 9: title: ")
