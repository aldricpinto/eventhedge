def calculate_hedge(
    estimated_event_probability,
    potential_loss,
    coverage_ratio,
    contract_price,
    contract_payout=1.0
):
    """
    Calculate the financial impact of hedging an event-driven risk
    using a binary event contract.

    Parameters
    ----------
    estimated_event_probability : float
        Company's internal probability estimate for the event (0 to 1).

    potential_loss : float
        Financial loss if the event occurs.

    coverage_ratio : float
        Fraction of the potential loss the company wants to hedge (0 to 1).

    contract_price : float
        Current market price of one event contract.

    contract_payout : float
        Payout per contract if the event occurs. Defaults to $1.

    Returns
    -------
    dict
        Hedge cost, expected losses, worst-case losses, and related metrics.
    """

    # Basic validation
    if not 0 <= estimated_event_probability <= 1:
        raise ValueError("Estimated event probability must be between 0 and 1.")

    if potential_loss < 0:
        raise ValueError("Potential loss cannot be negative.")

    if not 0 <= coverage_ratio <= 1:
        raise ValueError("Coverage ratio must be between 0 and 1.")

    if contract_payout <= 0:
        raise ValueError("Contract payout must be greater than 0.")

    if not 0 <= contract_price <= contract_payout:
        raise ValueError(
            "Contract price must be between 0 and the contract payout."
        )

    # Market probability implied by contract price
    market_implied_probability = contract_price / contract_payout

    # Expected loss if the company does nothing
    expected_loss_without_hedge = (
        estimated_event_probability * potential_loss
    )

    # Dollar amount of exposure we want protected
    target_protection = coverage_ratio * potential_loss

    # Number of contracts required to provide that protection
    contracts_needed = target_protection / contract_payout

    # Upfront cost of purchasing the hedge
    hedge_cost = contracts_needed * contract_price

    # If the event occurs:
    # loss - hedge payout + hedge cost
    net_loss_if_event = (
        potential_loss
        - target_protection
        + hedge_cost
    )

    # If the event does not occur:
    # there is no event loss, but the hedge premium is lost
    net_loss_if_no_event = hedge_cost

    # Probability-weighted loss after hedging
    expected_loss_with_hedge = (
        estimated_event_probability * net_loss_if_event
        + (1 - estimated_event_probability) * net_loss_if_no_event
    )

    # Change in expected loss
    expected_loss_reduction = (
        expected_loss_without_hedge
        - expected_loss_with_hedge
    )

    # Worst case = event occurs
    worst_case_loss_without_hedge = potential_loss
    worst_case_loss_with_hedge = net_loss_if_event

    worst_case_reduction = (
        worst_case_loss_without_hedge
        - worst_case_loss_with_hedge
    )

    return {
        "market_implied_probability": market_implied_probability,
        "expected_loss_without_hedge": expected_loss_without_hedge,
        "target_protection": target_protection,
        "contracts_needed": contracts_needed,
        "hedge_cost": hedge_cost,
        "net_loss_if_event": net_loss_if_event,
        "net_loss_if_no_event": net_loss_if_no_event,
        "expected_loss_with_hedge": expected_loss_with_hedge,
        "expected_loss_reduction": expected_loss_reduction,
        "worst_case_loss_without_hedge": worst_case_loss_without_hedge,
        "worst_case_loss_with_hedge": worst_case_loss_with_hedge,
        "worst_case_reduction": worst_case_reduction,
    }