"""LangChain agent for Ask Moeez financial assistant."""

from __future__ import annotations

import json
from pathlib import Path

from langchain.agents import create_agent
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

from src.config import OPENAI_MODEL, has_openai_key
from src.prompts import SYSTEM_PROMPT
from src.tools import (
    analyze_churn,
    format_churn_report,
    format_dcf_report,
    load_sample_telecom_churn,
    run_dcf,
)

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
SAMPLE_CHURN = DATA_DIR / "sample_telecom_churn.csv"


@tool
def calculate_dcf(
    base_fcf: float,
    growth_year_1: float,
    growth_year_2: float,
    growth_year_3: float,
    wacc: float,
    terminal_growth: float,
) -> str:
    """
    Run a 3-year explicit-period DCF plus terminal value.
    All growth and rate inputs are decimals (e.g. 0.08 for 8%).
    base_fcf is in USD millions.
    """
    result = run_dcf(
        base_fcf=base_fcf,
        growth_rates=[growth_year_1, growth_year_2, growth_year_3],
        wacc=wacc,
        terminal_growth=terminal_growth,
    )
    return format_dcf_report(result)


@tool
def analyze_telecom_churn_sample() -> str:
    """
    Analyze bundled sample telecom customer data for churn drivers:
    contract type, tenure, and monthly charges.
    """
    if not SAMPLE_CHURN.exists():
        return "Sample churn dataset not found. Add data/sample_telecom_churn.csv to the repo."
    df = load_sample_telecom_churn(str(SAMPLE_CHURN))
    result = analyze_churn(df)
    return format_churn_report(result)


@tool
def churn_scenario(
    customers: int,
    churn_rate_pct: float,
    avg_monthly_revenue: float,
) -> str:
    """
    Estimate monthly and annual revenue at risk from churn.
    churn_rate_pct is 0-100 (e.g. 26.5 for 26.5% churn).
    """
    rate = churn_rate_pct / 100
    churned = int(customers * rate)
    mrr_at_risk = churned * avg_monthly_revenue
    arr_at_risk = mrr_at_risk * 12
    return json.dumps(
        {
            "customers": customers,
            "churn_rate_pct": churn_rate_pct,
            "churned_customers": churned,
            "mrr_at_risk_usd": round(mrr_at_risk, 2),
            "arr_at_risk_usd": round(arr_at_risk, 2),
            "note": "Use for retention ROI and BI prioritization.",
        },
        indent=2,
    )


TOOLS = [calculate_dcf, analyze_telecom_churn_sample, churn_scenario]

FALLBACK_HINT = (
    "Ask Moeez demo mode (no OpenAI key): set OPENAI_API_KEY in .env.\n"
    "Try: 'Run a DCF with base FCF 120, growth 8/6/5%, WACC 10%, terminal 2%'\n"
    "Or: 'Analyze telecom churn from the sample dataset'"
)


def _extract_reply(messages: list) -> str:
    for msg in reversed(messages):
        if isinstance(msg, AIMessage) and msg.content:
            return str(msg.content)
    return "No response generated."


def run_query(question: str) -> str:
    if not has_openai_key():
        return _fallback_answer(question)

    graph = create_agent(
        model=ChatOpenAI(model=OPENAI_MODEL, temperature=0.3),
        tools=TOOLS,
        system_prompt=SYSTEM_PROMPT,
    )
    result = graph.invoke({"messages": [HumanMessage(content=question)]})
    return _extract_reply(result.get("messages", []))


def _fallback_answer(question: str) -> str:
    q = question.lower()
    if "dcf" in q or "valuation" in q or "wacc" in q:
        try:
            result = run_dcf(
                base_fcf=120.0,
                growth_rates=[0.08, 0.06, 0.05],
                wacc=0.10,
                terminal_growth=0.02,
            )
            return format_dcf_report(result) + "\n\n" + FALLBACK_HINT
        except Exception as e:
            return f"DCF error: {e}\n\n{FALLBACK_HINT}"
    if "churn" in q:
        if SAMPLE_CHURN.exists():
            df = load_sample_telecom_churn(str(SAMPLE_CHURN))
            return format_churn_report(analyze_churn(df)) + "\n\n" + FALLBACK_HINT
        return f"Churn sample missing.\n\n{FALLBACK_HINT}"
    return (
        "Ask Moeez — AI-Powered Financial Assistant (J.P. Morgan–inspired workflow).\n"
        "Ask about DCF valuation, churn insights, or retention revenue at risk.\n\n"
        + FALLBACK_HINT
    )
