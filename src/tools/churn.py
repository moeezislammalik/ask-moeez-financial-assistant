"""Churn analytics helpers for Ask Moeez."""

from __future__ import annotations

import pandas as pd


def load_sample_telecom_churn(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def analyze_churn(df: pd.DataFrame) -> dict:
    """
    Analyze churn from a telecom-style dataset.
    Expects columns: Churn (Yes/No), tenure, MonthlyCharges, Contract, InternetService.
    """
    total = len(df)
    churn_col = "Churn" if "Churn" in df.columns else "churn"
    churned = (df[churn_col].astype(str).str.lower() == "yes").sum()
    churn_rate = churned / total if total else 0.0

    by_contract = {}
    if "Contract" in df.columns:
        grp = df.groupby("Contract")[churn_col].apply(
            lambda s: (s.astype(str).str.lower() == "yes").mean()
        )
        by_contract = {k: round(v * 100, 1) for k, v in grp.items()}

    avg_tenure_churned = avg_tenure_retained = None
    if "tenure" in df.columns:
        mask = df[churn_col].astype(str).str.lower() == "yes"
        avg_tenure_churned = round(df.loc[mask, "tenure"].mean(), 1)
        avg_tenure_retained = round(df.loc[~mask, "tenure"].mean(), 1)

    avg_mrr_churned = None
    if "MonthlyCharges" in df.columns:
        mask = df[churn_col].astype(str).str.lower() == "yes"
        avg_mrr_churned = round(df.loc[mask, "MonthlyCharges"].mean(), 2)

    insights = []
    if by_contract:
        worst = max(by_contract, key=by_contract.get)
        insights.append(f"Highest churn by contract: {worst} ({by_contract[worst]}%).")
    if avg_tenure_churned is not None and avg_tenure_retained is not None:
        insights.append(
            f"Churned customers avg tenure {avg_tenure_churned} mo vs "
            f"retained {avg_tenure_retained} mo — early-life retention focus."
        )
    if avg_mrr_churned is not None:
        insights.append(f"Churned segment avg monthly charges: ${avg_mrr_churned}.")

    return {
        "customers": total,
        "churn_rate_pct": round(churn_rate * 100, 2),
        "churned_count": int(churned),
        "churn_by_contract_pct": by_contract,
        "insights": insights,
    }


def format_churn_report(result: dict) -> str:
    lines = [
        "Churn Analysis",
        f"- Customers: {result['customers']:,}",
        f"- Churn rate: {result['churn_rate_pct']}% ({result['churned_count']:,} churned)",
    ]
    if result["churn_by_contract_pct"]:
        lines.append("- Churn by contract:")
        for k, v in result["churn_by_contract_pct"].items():
            lines.append(f"    {k}: {v}%")
    if result["insights"]:
        lines.append("- Insights:")
        for i in result["insights"]:
            lines.append(f"    • {i}")
    return "\n".join(lines)
