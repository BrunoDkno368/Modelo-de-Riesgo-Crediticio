import matplotlib.pyplot as plt

def plot_aging_distribution(df):
    df["aging_bucket"].value_counts().plot(kind="bar")
    plt.title("Distribución Aging de Cartera")
    plt.xlabel("Bucket")
    plt.ylabel("Cantidad Clientes")
    plt.show()
