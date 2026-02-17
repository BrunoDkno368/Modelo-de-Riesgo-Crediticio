
#simula cartera real de clientes 
import numpy as np
import pandas as pd
from .config import RANDOM_STATE

def generate_collections_data(n_clients=5000):
    np.random.seed(RANDOM_STATE)

    client_id = np.arange(1, n_clients + 1)
    loan_amount = np.random.normal(200000, 80000, n_clients)
    days_past_due = np.random.choice(
        [0, 10, 25, 45, 75, 120],
        size=n_clients,
        p=[0.5, 0.15, 0.1, 0.1, 0.1, 0.05]
    )

    outstanding_balance = loan_amount * np.random.uniform(0.2, 1, n_clients)

    recovery_probability = np.where(
        days_past_due > 90,
        np.random.uniform(0.1, 0.4, n_clients),
        np.random.uniform(0.5, 0.9, n_clients)
    )

    df = pd.DataFrame({
        "client_id": client_id,
        "loan_amount": loan_amount,
        "days_past_due": days_past_due,
        "outstanding_balance": outstanding_balance,
        "recovery_probability": recovery_probability
    })

    return df
