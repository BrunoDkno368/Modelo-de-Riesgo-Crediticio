def calculate_par(df, threshold):
    total_portfolio = df["outstanding_balance"].sum()
    par_value = df[df["days_past_due"] >= threshold]["outstanding_balance"].sum()
    return par_value / total_portfolio

def calculate_recovery_rate(df):
    recovered = (
        df["outstanding_balance"] * df["recovery_probability"]
    ).sum()
    total = df["outstanding_balance"].sum()
    return recovered / total
