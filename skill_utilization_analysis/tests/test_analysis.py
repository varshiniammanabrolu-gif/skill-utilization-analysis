from src.analysis import categorize, find_gaps, find_underutilized, match_score
from src.data_loader import parse_skills


def test_parse_skills():
    assert parse_skills("Python:4;SQL:3") == {"Python": 4, "SQL": 3}
    assert parse_skills("") == {}


def test_match_score_caps_extra_level():
    assert match_score({"Python": 5}, {"Python": 4, "SQL": 4}) == 50.0


def test_gaps_and_underutilized():
    skills, req = {"Python": 2, "Cloud": 4}, {"Python": 4}
    assert find_gaps(skills, req) == {"Python": 2}
    assert find_underutilized(skills, req) == {"Cloud": 4}


def test_categories():
    assert categorize(40, 3) == "Skill Gap"
    assert categorize(90, 2) == "Underutilized"
    assert categorize(90, 0) == "Well Aligned"
    assert categorize(70, 0) == "Needs Upskilling"
