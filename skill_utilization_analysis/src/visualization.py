"""Saves charts as PNG files."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def _save(ax, title, path):
    ax.set_title(title)
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()


def make_charts(results, departments, skills, out):
    _save(results["category"].value_counts().plot.bar(figsize=(7, 4), rot=0),
          "Employees by category", out / "category_distribution.png")
    _save(departments.plot.bar(x="department", y="avg_match", legend=False, figsize=(7, 4), rot=0),
          "Average match score (%) by department", out / "department_match.png")
    _save(skills.plot.bar(x="skill", y=["shortfall", "unused"], figsize=(10, 5)),
          "Skill shortfall vs unused supply", out / "skill_imbalance.png")
