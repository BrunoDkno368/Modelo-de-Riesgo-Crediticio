import pandas as pd
from .config import AGING_BUCKETS

def assign_aging_bucket(days):
    for bucket, (min_d, max_d) in AGING_BUCKETS.items():
        if min_d <= days <= max_d:
            return bucket
    return "Unknown"

def apply_aging(df):
    df['aging_bucket'] = df['days_past_due'].apply(assign_aging_bucket)
    return df