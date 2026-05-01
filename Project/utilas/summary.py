def generate_summary(df):
    insights = []

    numeric_cols = df.select_dtypes(include=['int64','float64']).columns

    for col in numeric_cols:
        mean_val = df[col].mean()
        max_val = df[col].max()
        min_val = df[col].min()

        insights.append(f"{col}: Avg={mean_val:.2f}, Max={max_val}, Min={min_val}")

        # Problem detection (rule-based)
        if df[col].std() > mean_val:
            insights.append(f" High variation in {col}")
            insights.append(f"Solution: Stabilize {col} with better control strategy")

    return insights