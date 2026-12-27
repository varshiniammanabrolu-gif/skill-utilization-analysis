"""Interactive dashboard: streamlit run dashboard/app.py"""
import sys
from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.analysis import analyze_employees, department_summary, skill_supply_demand
from src.data_loader import load_employees, load_roles

st.set_page_config(page_title="Skill Utilization", layout="wide")
st.title("Skill Utilization Imbalance Analysis")
employees = load_employees(ROOT / "data" / "employees.csv")
roles = load_roles(ROOT / "data" / "role_requirements.csv")
choice = st.sidebar.multiselect("Department", sorted(employees["department"].unique()))
if choice:
    employees = employees[employees["department"].isin(choice)]
results = analyze_employees(employees, roles)

a, b, c = st.columns(3)
a.metric("Employees", len(results))
b.metric("Average match", f"{results['match_score'].mean():.1f}%")
c.metric("Underutilized", int((results["category"] == "Underutilized").sum()))
st.subheader("Categories")
st.bar_chart(results["category"].value_counts())
st.subheader("Departments")
st.dataframe(department_summary(results), hide_index=True)
st.subheader("Skill supply and demand")
st.dataframe(skill_supply_demand(employees, roles), hide_index=True)
st.subheader("Employees")
st.dataframe(results, hide_index=True)
