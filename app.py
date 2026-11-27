import pandas as pd
import streamlit as st

from hedge_model import calculate_hedge


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="EventHedge",
    page_icon="📊",
    layout="wide"
)


# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("EventHedge")
st.subheader("Corporate Event Risk Hedging Simulator")

st.write(
    "Explore how prediction-market contracts could be used to hedge "
    "financial exposure to binary corporate events."
)

st.caption(
    "Simulation and decision-support tool. "
    "Does not execute trades or provide financial advice."
)

st.divider()


# --------------------------------------------------
# Sidebar inputs
# --------------------------------------------------

st.sidebar.header("Scenario")

potential_loss = st.sidebar.number_input(
    "Potential Loss ($)",
    min_value=0,
    value=20_000_000,
    step=1_000_000
)

internal_probability = (
    st.sidebar.slider(
        "Internal Event Probability (%)",
        min_value=0,
        max_value=100,
        value=40,
        step=1
    )
    / 100
)

contract_price = st.sidebar.slider(
    "Prediction Contract Price ($)",
    min_value=0.01,
    max_value=0.99,
    value=0.25,
    step=0.01
)

coverage = (
    st.sidebar.slider(
        "Hedge Coverage (%)",
        min_value=0,
        max_value=100,
        value=75,
        step=5
    )
    / 100
)


# --------------------------------------------------
# Calculate selected hedge
# --------------------------------------------------

result = calculate_hedge(
    estimated_event_probability=internal_probability,
    potential_loss=potential_loss,
    coverage_ratio=coverage,
    contract_price=contract_price,
    contract_payout=1.0
)


# --------------------------------------------------
# Market view
# --------------------------------------------------

st.header("Market vs. Internal View")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Internal Probability",
    f"{internal_probability:.0%}"
)

col2.metric(
    "Market-Implied Probability",
    f"{result['market_implied_probability']:.0%}"
)

probability_gap = (
    internal_probability
    - result["market_implied_probability"]
)

col3.metric(
    "Probability Gap",
    f"{probability_gap * 100:+.0f} pts"
)


if probability_gap > 0:

    st.success(
        "Your internal estimate is above the market-implied probability. "
        "Under these assumptions, the market may be underpricing the event risk."
    )

elif probability_gap < 0:

    st.warning(
        "Your internal estimate is below the market-implied probability. "
        "Under these assumptions, the hedge may be expensive relative to "
        "your view of the risk."
    )

else:

    st.info(
        "Your internal estimate matches the market-implied probability."
    )


# --------------------------------------------------
# Selected hedge
# --------------------------------------------------

st.header("Selected Hedge")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Coverage",
    f"{coverage:.0%}"
)

col2.metric(
    "Hedge Cost",
    f"${result['hedge_cost'] / 1_000_000:.2f}M"
)

col3.metric(
    "Contracts Needed",
    f"{result['contracts_needed']:,.0f}"
)


# --------------------------------------------------
# Risk impact
# --------------------------------------------------

st.header("Risk Impact")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Expected Loss Without Hedge",
    f"${result['expected_loss_without_hedge'] / 1_000_000:.2f}M"
)

col2.metric(
    "Expected Loss With Hedge",
    f"${result['expected_loss_with_hedge'] / 1_000_000:.2f}M",
    delta=(
        f"${result['expected_loss_reduction'] / 1_000_000:.2f}M reduction"
    )
)

col3.metric(
    "Worst-Case Loss With Hedge",
    f"${result['worst_case_loss_with_hedge'] / 1_000_000:.2f}M",
    delta=(
        f"${result['worst_case_reduction'] / 1_000_000:.2f}M reduction"
    )
)


# --------------------------------------------------
# Outcome scenarios
# --------------------------------------------------

st.header("Outcome Scenarios")

col1, col2 = st.columns(2)

col1.metric(
    "Loss If Event Occurs",
    f"${result['net_loss_if_event'] / 1_000_000:.2f}M"
)

col2.metric(
    "Loss If Event Does Not Occur",
    f"${result['net_loss_if_no_event'] / 1_000_000:.2f}M"
)


# --------------------------------------------------
# Hedge coverage analysis
# --------------------------------------------------

st.header("Hedge Coverage Tradeoff")

st.write(
    "Compare expected loss and worst-case exposure across different "
    "hedge coverage levels."
)

coverage_levels = [
    0.00,
    0.25,
    0.50,
    0.75,
    1.00
]

rows = []

for coverage_level in coverage_levels:

    scenario = calculate_hedge(
        estimated_event_probability=internal_probability,
        potential_loss=potential_loss,
        coverage_ratio=coverage_level,
        contract_price=contract_price,
        contract_payout=1.0
    )

    rows.append({
        "Coverage": f"{coverage_level:.0%}",
        "Expected Loss ($M)":
            scenario["expected_loss_with_hedge"] / 1_000_000,
        "Worst-Case Loss ($M)":
            scenario["worst_case_loss_with_hedge"] / 1_000_000
    })


coverage_df = pd.DataFrame(rows)

import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10, 5))

coverage_percentages = [0, 25, 50, 75, 100]

ax.plot(
    coverage_percentages,
    coverage_df["Expected Loss ($M)"],
    marker="o",
    linewidth=2,
    label="Expected Loss"
)

ax.plot(
    coverage_percentages,
    coverage_df["Worst-Case Loss ($M)"],
    marker="o",
    linewidth=2,
    label="Worst-Case Loss"
)

ax.set_xlabel("Hedge Coverage (%)")
ax.set_ylabel("Loss ($M)")
ax.set_title("Risk vs. Hedge Coverage")

ax.set_xticks(coverage_percentages)

ax.legend()
ax.grid(alpha=0.3)

fig.tight_layout()

st.pyplot(fig)


# --------------------------------------------------
# Scenario comparison table
# --------------------------------------------------

st.subheader("Coverage Comparison")

display_df = coverage_df.copy()

display_df["Expected Loss ($M)"] = (
    display_df["Expected Loss ($M)"]
    .map(lambda value: f"${value:.2f}M")
)

display_df["Worst-Case Loss ($M)"] = (
    display_df["Worst-Case Loss ($M)"]
    .map(lambda value: f"${value:.2f}M")
)

st.dataframe(
    display_df,
    hide_index=True,
    use_container_width=True
)


# --------------------------------------------------
# Decision insight
# --------------------------------------------------

st.header("Decision Insight")

market_probability = result["market_implied_probability"]

if internal_probability > market_probability:

    st.write(
        f"The company estimates a {internal_probability:.0%} probability "
        f"of the event, while the market implies approximately "
        f"{market_probability:.0%}. In this simplified model, increasing "
        f"hedge coverage reduces expected loss because the company's "
        f"internal estimate is above the market-implied probability."
    )

elif internal_probability < market_probability:

    st.write(
        f"The company estimates a {internal_probability:.0%} probability "
        f"of the event, while the market implies approximately "
        f"{market_probability:.0%}. In this simplified model, increasing "
        f"hedge coverage increases expected loss, although it can still "
        f"reduce worst-case exposure."
    )

else:

    st.write(
        f"The internal and market-implied probabilities are both "
        f"{internal_probability:.0%}. Under this simplified model, "
        f"hedging primarily changes the distribution of risk rather "
        f"than expected loss."
    )


st.divider()

st.caption(
    "EventHedge is an educational simulation. Real-world hedging decisions "
    "may also depend on liquidity, transaction costs, contract limits, "
    "basis risk, probability uncertainty, and organizational risk tolerance."
)