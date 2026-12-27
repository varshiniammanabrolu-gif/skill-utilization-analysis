"""Compares employee skills with role requirements."""
import pandas as pd


def match_score(skills, required):
    """Percentage of required skill levels that the employee covers."""
    total = sum(required.values())
    if total == 0:
        return 0.0
    covered = sum(min(skills.get(s, 0), lvl) for s, lvl in required.items())
    return round(100 * covered / total, 1)


def find_gaps(skills, required):
    return {s: lvl - skills.get(s, 0) for s, lvl in required.items() if skills.get(s, 0) < lvl}


def find_underutilized(skills, required, min_level=3):
    """Strong skills that the current role does not ask for."""
    return {s: l for s, l in skills.items() if s not in required and l >= min_level}


def categorize(score, underused_count):
    if score < 60:
        return "Skill Gap"
    if underused_count >= 2:
        return "Underutilized"
    if score >= 85:
        return "Well Aligned"
    return "Needs Upskilling"


def analyze_employees(employees, roles):
    rows = []
    for _, e in employees.iterrows():
        if e["role"] not in roles:
            raise ValueError(f"No requirements for role: {e['role']}")
        req, skills = roles[e["role"]], e["skill_map"]
        score = match_score(skills, req)
        under = find_underutilized(skills, req)
        best = max(roles, key=lambda r: match_score(skills, roles[r]))
        best_score = match_score(skills, roles[best])
        if best_score - score < 10:  # only suggest a clear improvement
            best, best_score = e["role"], score
        rows.append({
            "employee_id": e["employee_id"], "department": e["department"], "role": e["role"],
            "match_score": score,
            "skill_gaps": ", ".join(f"{s} (-{g})" for s, g in find_gaps(skills, req).items()),
            "underutilized_skills": ", ".join(under),
            "category": categorize(score, len(under)),
            "suggested_role": best, "suggested_role_score": best_score,
        })
    return pd.DataFrame(rows)


def department_summary(results):
    return (results.groupby("department")
            .agg(employees=("employee_id", "count"), avg_match=("match_score", "mean"),
                 skill_gap=("category", lambda c: (c == "Skill Gap").sum()),
                 underutilized=("category", lambda c: (c == "Underutilized").sum()))
            .round(1).reset_index())


def skill_supply_demand(employees, roles):
    """For each skill: positions needing it, holders at that level, and unused holders."""
    stats = {}
    for _, e in employees.iterrows():
        req = roles[e["role"]]
        for skill, lvl in req.items():
            row = stats.setdefault(skill, {"demand": 0, "qualified_in_role": 0, "unused": 0})
            row["demand"] += 1
            row["qualified_in_role"] += int(e["skill_map"].get(skill, 0) >= lvl)
        for skill in find_underutilized(e["skill_map"], req):
            stats.setdefault(skill, {"demand": 0, "qualified_in_role": 0, "unused": 0})["unused"] += 1
    df = pd.DataFrame.from_dict(stats, orient="index").rename_axis("skill").reset_index()
    df["shortfall"] = df["demand"] - df["qualified_in_role"]
    return df.sort_values("shortfall", ascending=False).reset_index(drop=True)
