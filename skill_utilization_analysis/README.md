# Skill Utilization Imbalance Analysis

Compares employee skills with role requirements to find skill gaps, underutilized
skills and better skill-to-role alignment.

**Note:** the data is synthetic (randomly generated) and only demonstrates the method.

## Setup
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python data/generate_data.py   # optional: recreate sample data
    python main.py                 # reports and charts in outputs/
    streamlit run dashboard/app.py # dashboard
    python -m pytest               # tests

## Structure
    data/        input CSVs and data generator
    src/         loading, analysis, charts, insights
    dashboard/   Streamlit app
    tests/       unit tests
    outputs/     generated results

## Method
- Skills are rated 1 to 5.
- Match score = covered required levels / total required levels x 100.
- Underutilized skill = level 3 or higher that the current role does not require.
- Category, checked in order: Skill Gap (score below 60), Underutilized (2+ unused
  skills), Well Aligned (85 or more), otherwise Needs Upskilling.
- Another role is suggested only if it scores at least 10 points higher.

## Using your own data
Replace the two CSVs in data/, keeping the same column names.

## Limitations
Thresholds are assumptions, and ratings ignore interests and performance.
