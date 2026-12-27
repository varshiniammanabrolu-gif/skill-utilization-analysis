"""Turns results into short written recommendations."""


def generate_insights(results, departments, skills):
    low = departments.loc[departments["avg_match"].idxmin()]
    gap = skills.iloc[0]
    unused = skills.loc[skills["unused"].idxmax()]
    moves = (results["suggested_role"] != results["role"]).sum()
    counts = results["category"].value_counts()
    return "\n".join([
        "# Skill Utilization Insights", "",
        f"- Employees analyzed: {len(results)}",
        f"- Average role match: {results['match_score'].mean():.1f}%",
        *[f"- {name}: {n}" for name, n in counts.items()],
        f"- Lowest matching department: {low['department']} ({low['avg_match']}%). Prioritise training here.",
        f"- Largest shortfall: {gap['skill']} ({gap['shortfall']} of {gap['demand']} positions).",
        f"- Most unused skill: {unused['skill']} ({unused['unused']} employees).",
        f"- Employees who may fit another role better: {moves}. Review with them before any change.",
    ]) + "\n"
