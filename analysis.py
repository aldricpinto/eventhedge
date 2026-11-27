import pandas as pd
import matplotlib.pyplot as plt

from hedge_model import calculate_hedge


# --------------------------------------------------
# Base scenario
# --------------------------------------------------

POTENTIAL_LOSS = 20_000_000
CONTRACT_PRICE = 0.25
CONTRACT_PAYOUT = 1.0

PROBABILITIES = [
    0.10,
    0.20,
    0.30,
    0.40,
    0.50,
    0.60
]

COVERAGE_RATIOS = [
    0.00,
    0.25,
    0.50,
    0.75,
    1.00
]


# --------------------------------------------------
# Generate scenario matrix
# --------------------------------------------------

rows = []

for probability in PROBABILITIES:

    for coverage in COVERAGE_RATIOS:

        result = calculate_hedge(
            estimated_event_probability=probability,
            potential_loss=POTENTIAL_LOSS,
            coverage_ratio=coverage,
            contract_price=CONTRACT_PRICE,
            contract_payout=CONTRACT_PAYOUT
        )

        rows.append({
            "Probability": probability,
            "Coverage": coverage,
            "Expected Loss Without Hedge":
                result["expected_loss_without_hedge"],
            "Expected Loss":
                result["expected_loss_with_hedge"],
            "Expected Loss Reduction":
                result["expected_loss_reduction"],
            "Hedge Cost":
                result["hedge_cost"],
            "Worst Case Loss":
                result["worst_case_loss_with_hedge"],
            "Worst Case Reduction":
                result["worst_case_reduction"]
        })


df = pd.DataFrame(rows)


# --------------------------------------------------
# Display scenario data
# --------------------------------------------------

print("\nEventHedge Scenario Analysis")
print("=" * 70)

print(df)


# --------------------------------------------------
# Find lowest expected-loss hedge for each
# probability estimate
# --------------------------------------------------

best_scenarios = df.loc[
    df.groupby("Probability")["Expected Loss"].idxmin()
]

print("\nLowest Expected Loss by Probability")
print("=" * 70)

print(
    best_scenarios[
        [
            "Probability",
            "Coverage",
            "Expected Loss",
            "Hedge Cost",
            "Worst Case Loss"
        ]
    ]
)


# --------------------------------------------------
# Example visualization
#
# Internal probability = 40%
# Market implied probability = 25%
# --------------------------------------------------

selected_probability = 0.40

scenario = df[
    df["Probability"] == selected_probability
]


plt.figure(figsize=(9, 5))

plt.plot(
    scenario["Coverage"] * 100,
    scenario["Expected Loss"] / 1_000_000,
    marker="o",
    label="Expected Loss"
)

plt.plot(
    scenario["Coverage"] * 100,
    scenario["Worst Case Loss"] / 1_000_000,
    marker="o",
    label="Worst Case Loss"
)

plt.xlabel("Hedge Coverage (%)")
plt.ylabel("Loss ($M)")

plt.title(
    "EventHedge: Expected Loss vs Worst-Case Exposure\n"
    "Internal Probability = 40% | Market Probability = 25%"
)

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()