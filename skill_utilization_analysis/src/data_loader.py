"""Loads and validates the input CSV files."""
import pandas as pd


def parse_skills(text):
    """'Python:4;SQL:3' -> {'Python': 4, 'SQL': 3}"""
    if pd.isna(text) or not str(text).strip():
        return {}
    result = {}
    for item in str(text).split(";"):
        if not item.strip():
            continue
        name, level = item.rsplit(":", 1)
        level = int(level)
        if not 1 <= level <= 5:
            raise ValueError(f"Skill level must be 1-5: {item}")
        result[name.strip()] = level
    return result


def load_employees(path):
    df = pd.read_csv(path)
    missing = {"employee_id", "department", "role", "skills"} - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    if df["employee_id"].duplicated().any():
        raise ValueError("Duplicate employee_id found")
    df["skill_map"] = df["skills"].apply(parse_skills)
    return df


def load_roles(path):
    df = pd.read_csv(path)
    return {role: dict(zip(g["skill"], g["required_level"])) for role, g in df.groupby("role")}
