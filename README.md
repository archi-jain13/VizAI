# VizAI — Data Visualization Assistant

An interactive **Streamlit** application that analyzes any CSV dataset, surfaces ranked statistical insights, recommends the most relevant charts, and generates a visual dashboard automatically.

---

## Features

- **Universal CSV analysis** — no hardcoded column names; works with any tabular CSV dataset.
- **Automatic column type detection** — classifies numerical, categorical, and datetime columns (datetime threshold `> 70%` with `> 10` unique values).
- **Ranked & deduplicated insights** — covers numerical extremes (highest/lowest averages), categorical summaries & dominance, top correlations (`|r| >= 0.7`), trends over time, missing values, IQR-based outliers (`1.5 × IQR`), variability, skewness, and data quality warnings.
- **Smart chart recommendation engine** — scores and ranks visualizations using column types, category cardinality, dataset size, and correlations.
- **Auto-generated visual dashboard** — renders charts in memory (PNG bytes via Matplotlib's `Agg` backend and Seaborn), safe for headless Linux servers and concurrent users.
- **CLI pipeline mode** — run analysis and recommendations directly in the terminal via `run.py`.

---

## Project Structure

```text
.
├── app.py                                   # Streamlit web app (VizAI Intelligence Studio)
├── run.py                                   # CLI pipeline (analyze + recommend)
├── requirements.txt                         # Python dependencies
├── data/
│   └── synthetic_employee_data.csv          # Sample dataset
├── data_engine/
│   ├── data_loader.py                       # Auto-discovers latest CSV in data/
│   └── analyzer.py                          # Column detection, stats, outliers, insights
├── chart_engine/
│   ├── recommender.py                       # Chart recommendation scoring engine
│   └── visualization_generator.py           # Matplotlib/Seaborn chart rendering
├── tests/
│   └── test_chart_recommender_integration.py
├── example_usage.py                         # Basic analyzer usage example
└── example_usage_enhanced.py                # Extended analyzer usage example
```

---

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Streamlit web app

```bash
streamlit run app.py
```

Open **http://localhost:8501** in your browser and upload a CSV file (such as `data/synthetic_employee_data.csv`).

### 3. Run the CLI pipeline (optional)

```bash
python run.py
```

Automatically loads the latest CSV (alphabetically) from `data/`, prints the dataset summary and ranked insights, and displays recommended charts.

---

## Module Usage

### Data Analyzer (`data_engine/analyzer.py`)

```python
import pandas as pd
from data_engine.analyzer import analyze_data

df = pd.read_csv("data/synthetic_employee_data.csv")
analysis = analyze_data(df)  # Or analyze_data() to auto-load from data/
```

Returned dictionary keys:

- `column_types` — `{"numerical": [...], "categorical": [...], "datetime": [...]}`
- `row_count` — total row count (`int`)
- `category_cardinality` — unique counts per categorical column
- `dataset_size_bucket` — size classification (`small` / `medium` / `large`)
- `missing_values` — missing value counts per column
- `outliers` — IQR-based outlier counts per numerical column
- `basic_stats` — descriptive statistics for numerical columns
- `correlation_matrix` — Pearson correlation `DataFrame`
- `insights` — deduplicated list of ranked insight strings

### Chart Recommender (`chart_engine/recommender.py`)

```python
from chart_engine.recommender import recommend_charts

result = recommend_charts(analysis)
charts = result["recommended_charts"]
```

### Visualization Generator (`chart_engine/visualization_generator.py`)

```python
from chart_engine.visualization_generator import generate_visualizations

# Returns in-memory PNG bytes (used by app.py for multi-user safety)
png_bytes_list = generate_visualizations(df, charts[:2], save_path=None)

# Or save PNG files to disk (default: save_path="static")
file_paths = generate_visualizations(df, charts[:2], save_path="static")
```

Supported chart types: `histogram`, `bar`, `scatter`, `scatter_plot`, `line`, `regression_plot`.

---

## Deploying to Streamlit Community Cloud

1. Push this folder as the root of a GitHub repository (branch `main`).
2. Visit [share.streamlit.io](https://share.streamlit.io/), sign in with GitHub, and click **New app** / **Create app**.
3. Select your repository, branch `main`, and main file path `app.py`.
4. Click **Deploy**.
