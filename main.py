from src.data_generation import generate_collections_data
from src.aging import apply_aging
from src.metrics import calculate_par, calculate_recovery_rate
from src.roll_rates import calculate_roll_rate
from src.visualization import plot_aging_distribution

def main():

    df = generate_collections_data()

    df = apply_aging(df)

    par30 = calculate_par(df, 30)
    par60 = calculate_par(df, 60)
    par90 = calculate_par(df, 90)

    recovery_rate = calculate_recovery_rate(df)

    roll_rate = calculate_roll_rate(df, "PAR_1_30", "PAR_31_60")

    print("PAR30:", round(par30, 4))
    print("PAR60:", round(par60, 4))
    print("PAR90:", round(par90, 4))
    print("Recovery Rate:", round(recovery_rate, 4))
    print("Roll Rate 1-30 → 31-60:", round(roll_rate, 4))

    plot_aging_distribution(df)

if __name__ == "__main__":
    main()
