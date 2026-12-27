"""Runs the whole pipeline: python main.py"""
from pathlib import Path
from src.analysis import analyze_employees, department_summary, skill_supply_demand
from src.data_loader import load_employees, load_roles
from src.insights import generate_insights
from src.visualization import make_charts

ROOT = Path(__file__).parent


def main():
    out = ROOT / "outputs"
    out.mkdir(exist_ok=True)
    employees = load_employees(ROOT / "data" / "employees.csv")
    roles = load_roles(ROOT / "data" / "role_requirements.csv")
    results = analyze_employees(employees, roles)
    departments = department_summary(results)
    skills = skill_supply_demand(employees, roles)
    results.to_csv(out / "employee_analysis.csv", index=False)
    departments.to_csv(out / "department_summary.csv", index=False)
    skills.to_csv(out / "skill_supply_demand.csv", index=False)
    make_charts(results, departments, skills, out)
    report = generate_insights(results, departments, skills)
    (out / "insights_report.md").write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
