import pandas as pd

def calculate_roll_rate(df, from_bucket, to_bucket):
    from_group = df[df["aging_bucket"] == from_bucket]
    transition = from_group[from_group["days_past_due"] > 30]
    
    if len(from_group) == 0:
        return 0
    
    return len(transition) / len(from_group)
