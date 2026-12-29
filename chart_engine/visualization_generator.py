import io
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

# Set global style
sns.set_style("whitegrid")
sns.set_palette("deep")


def generate_visualizations(df, recommendations, save_path="static"):
    """
    Generates charts based on recommendations.

    Parameters:
    - df: pandas DataFrame
    - recommendations: list of dicts
    - save_path: folder to save images, or None to return in-memory PNG bytes

    Returns:
    - list of saved chart paths (or PNG bytes when save_path is None)
    """

    # Create folder if saving to disk
    if save_path is not None and not os.path.exists(save_path):
        os.makedirs(save_path)

    outputs = []

    for i, rec in enumerate(recommendations):
        chart_type = rec.get("chart_type")
        cols = rec.get("columns")

        fig = plt.figure(figsize=(6, 4))
        try:
            # 📊 Histogram
            if chart_type == "histogram":
                sns.histplot(df[cols[0]], kde=True)

            # 📊 Bar Chart
            elif chart_type == "bar":
                sns.barplot(x=df[cols[0]], y=df[cols[1]])

            # 📊 Scatter Plot
            elif chart_type == "scatter":
                sns.scatterplot(x=df[cols[0]], y=df[cols[1]])

            # 📊 Line Chart
            elif chart_type == "line":
                sns.lineplot(x=df[cols[0]], y=df[cols[1]])

            # ✅ NEW: Scatter Plot (from recommender)
            elif chart_type == "scatter_plot":
                sns.scatterplot(x=df[cols[0]], y=df[cols[1]])

            # ✅ NEW: Regression Plot
            elif chart_type == "regression_plot":
                sns.regplot(x=df[cols[0]], y=df[cols[1]])

            else:
                print(f"Unsupported chart type: {chart_type}")
                continue

            # 🎨 Styling
            plt.title(f"{chart_type.upper()} Chart", fontsize=14)
            plt.xlabel(cols[0])

            if len(cols) > 1:
                plt.ylabel(cols[1])

            plt.tight_layout()

            # 💾 Return in-memory PNG bytes or save to disk
            if save_path is None:
                buffer = io.BytesIO()
                fig.savefig(buffer, format="png")
                outputs.append(buffer.getvalue())
            else:
                file_name = f"{chart_type}_{i}.png"
                file_path = os.path.join(save_path, file_name)
                fig.savefig(file_path)
                outputs.append(file_path)
                print(f"Saved: {file_path}")

        except Exception as e:
            print(f"Error generating {chart_type}: {e}")
        finally:
            plt.close(fig)

    return outputs


# 🔥 Optional: Direct Run (for testing only)
if __name__ == "__main__":
    import pandas as pd

    # Dummy data for testing
    data = {
        "age": [22, 25, 30, 35, 40, 22, 25],
        "salary": [20000, 25000, 30000, 35000, 40000, 22000, 26000],
        "department": ["A", "B", "A", "B", "C", "A", "C"]
    }

    df = pd.DataFrame(data)

    recommendations = [
        {"type": "histogram", "columns": ["age"]},
        {"type": "scatter", "columns": ["age", "salary"]},
        {"type": "bar", "columns": ["department", "salary"]},
        {"type": "line", "columns": ["age", "salary"]}
    ]

    generate_visualizations(df, recommendations)
