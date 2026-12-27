"""Creates synthetic sample data. Run: python data/generate_data.py"""
import random
from pathlib import Path
import pandas as pd

HERE = Path(__file__).parent
ROLES = {
    "Data Analyst": ("Analytics", {"SQL": 4, "Excel": 4, "Python": 3, "Power BI": 3, "Statistics": 3}),
    "Data Scientist": ("Analytics", {"Python": 4, "Machine Learning": 4, "Statistics": 4, "SQL": 3}),
    "Backend Developer": ("Engineering", {"Python": 4, "SQL": 3, "APIs": 4, "Git": 3}),
    "DevOps Engineer": ("Engineering", {"Cloud": 4, "Docker": 4, "Git": 3, "Linux": 4}),
    "HR Executive": ("HR", {"Communication": 4, "Recruitment": 4, "Excel": 3}),
    "Project Manager": ("Operations", {"Communication": 4, "Project Management": 4, "Excel": 3}),
}


def main(n=120, seed=42):
    rng = random.Random(seed)
    all_skills = sorted({s for _, req in ROLES.values() for s in req})
    employees = []
    for i in range(1, n + 1):
        role = rng.choice(list(ROLES))
        dept, req = ROLES[role]
        skills = {s: max(1, min(5, lvl + rng.choice([-2, -1, 0, 0, 1])))
                  for s, lvl in req.items() if rng.random() > 0.12}
        extra = [s for s in all_skills if s not in req]
        for s in rng.sample(extra, rng.randint(0, 4)):
            skills[s] = rng.randint(2, 5)
        employees.append({"employee_id": f"E{i:03d}", "department": dept, "role": role,
                          "skills": ";".join(f"{k}:{v}" for k, v in skills.items())})
    pd.DataFrame(employees).to_csv(HERE / "employees.csv", index=False)
    pd.DataFrame([{"role": r, "skill": s, "required_level": l}
                  for r, (_, req) in ROLES.items() for s, l in req.items()]
                 ).to_csv(HERE / "role_requirements.csv", index=False)


if __name__ == "__main__":
    main()
