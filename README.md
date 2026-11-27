# EventHedge

**AI-Powered Corporate Event Risk Hedging Simulator**

EventHedge is a decision-support tool for exploring how prediction-market contracts could be used to hedge corporate event risk.

A company may face a large financial loss if a specific event occurs — a regulatory decision, supply-chain disruption, policy change, election outcome, or other binary event. EventHedge helps answer:

> **How exposed are we, what probability is the market pricing, and how much of that exposure should we hedge?**

EventHedge is a simulation and decision-support project. It does not execute real trades or provide financial advice.

---

## Demo

![EventHedge Dashboard](screenshots/eventhedgedashboard.png)

![Outcome Scenarios](screenshots/outcome_analysis.png)

![Decision Insight](screenshots/insight.png)

*Interactive scenario analysis comparing internal event probability, market-implied probability, hedge cost, expected loss, and worst-case exposure.*
---

## Example

Suppose a company could lose **$20M** if an event occurs.

The company estimates:

- Internal probability of event: **40%**
- Potential financial loss: **$20M**

A prediction-market contract for the event currently costs:

- Contract price: **$0.25**
- Contract payout if event occurs: **$1.00**

The market-implied probability is therefore:

```text
$0.25 / $1.00 = 25%
```

The company believes the event has a **40% probability**, while the market is pricing approximately **25%**.

EventHedge lets the user simulate different hedge levels and compare their financial impact.

---

## What EventHedge Calculates

For a given scenario, EventHedge calculates:

- Market-implied event probability
- Expected loss without hedging
- Target hedge protection
- Number of contracts required
- Hedge cost
- Loss if the event occurs
- Loss if the event does not occur
- Expected loss after hedging
- Expected-loss reduction
- Worst-case loss before and after hedging

The simulator can compare multiple hedge levels, such as:

```text
0%
25%
50%
75%
100%
```

This makes the tradeoff between **hedging cost, expected loss, and worst-case exposure** visible.

---

## Core Model

Without a hedge:

```text
Expected Loss = Internal Event Probability × Potential Loss
```

For a hedge:

```text
Target Protection = Coverage Ratio × Potential Loss

Contracts Needed = Target Protection / Contract Payout

Hedge Cost = Contracts Needed × Contract Price
```

If the event occurs:

```text
Net Loss = Potential Loss - Hedge Protection + Hedge Cost
```

If the event does not occur:

```text
Net Loss = Hedge Cost
```

Expected loss after hedging is:

```text
Expected Loss =
P(Event) × Loss If Event
+
P(No Event) × Loss If No Event
```

---

## Internal View vs. Market View

One of the central ideas behind EventHedge is comparing the company's internal probability estimate with the probability implied by the market.

For a binary contract paying $1:

```text
Market-Implied Probability = Contract Price / Contract Payout
```

If:

```text
Internal Probability > Market-Implied Probability
```

the company believes the event is more likely than the market currently implies.

If:

```text
Internal Probability < Market-Implied Probability
```

the hedge may be expensive relative to the company's internal view.

This does **not** automatically determine the appropriate hedge. Companies may also care about risk tolerance, hedge budgets, liquidity, uncertainty in probability estimates, and limits on acceptable downside exposure.

---

## Example Result

Using:

```text
Potential Loss:        $20M
Internal Probability:  40%
Market Probability:    25%
Hedge Coverage:        75%
```

EventHedge calculates:

```text
Expected Loss Without Hedge:  $8.00M
Hedge Cost:                    $3.75M
Expected Loss With Hedge:      $5.75M
Worst-Case Loss With Hedge:    $8.75M
```

In this simplified scenario, the hedge reduces both expected loss and worst-case exposure because the company's internal probability estimate is higher than the probability implied by the contract price.

---

## Project Structure

```text
eventhedge/
│
├── hedge_model.py
│   └── Core hedge calculations
│
├── analysis.py
│   └── Scenario analysis and model validation
│
├── app.py
│   └── Interactive Streamlit application
│
├── requirements.txt
│   └── Python dependencies
│
└── README.md
```

---

## Running EventHedge

Clone the repository and install the dependencies:

```bash
pip install -r requirements.txt
```

Run the interactive application:

```bash
streamlit run app.py
```

For standalone scenario analysis:

```bash
python analysis.py
```

---

## Tech Stack

- Python
- Pandas
- Matplotlib
- Streamlit

---

## Current Scope

The current MVP focuses on transparent hedge simulation for binary event contracts.

Potential future extensions include:

- Prediction-market data integrations
- AI-assisted event research
- Probability-estimation workflows
- Scenario stress testing
- Hedge-budget constraints
- Portfolio-level event exposure
- Options-based hedging
- Automated risk memos

---

## Disclaimer

EventHedge is an educational and portfolio project designed to explore event-risk modeling and hedging concepts.

It is not a trading platform, does not execute transactions, and should not be considered financial or investment advice.