"""DCF valuation helpers for Ask Moeez."""

from __future__ import annotations


def run_dcf(
    base_fcf: float,
    growth_rates: list[float],
    wacc: float,
    terminal_growth: float,
) -> dict:
    """
    Two-stage DCF: explicit forecast years + Gordon terminal value.

    Args:
        base_fcf: Free cash flow in year 0 (USD millions).
        growth_rates: YoY FCF growth for each explicit year (e.g. [0.08, 0.06, 0.05]).
        wacc: Weighted average cost of capital (decimal, e.g. 0.10).
        terminal_growth: Perpetuity growth rate (decimal, must be < wacc).
    """
    if wacc <= terminal_growth:
        raise ValueError("WACC must be greater than terminal growth rate.")

    projected: list[dict] = []
    fcf = base_fcf
    pv_explicit = 0.0

    for year, g in enumerate(growth_rates, start=1):
        fcf *= 1 + g
        discount = (1 + wacc) ** year
        pv = fcf / discount
        pv_explicit += pv
        projected.append({"year": year, "fcf": round(fcf, 2), "pv": round(pv, 2), "growth": g})

    terminal_fcf = fcf * (1 + terminal_growth)
    terminal_value = terminal_fcf / (wacc - terminal_growth)
    pv_terminal = terminal_value / ((1 + wacc) ** len(growth_rates))
    enterprise_value = pv_explicit + pv_terminal

    return {
        "base_fcf": base_fcf,
        "wacc_pct": round(wacc * 100, 2),
        "terminal_growth_pct": round(terminal_growth * 100, 2),
        "pv_explicit": round(pv_explicit, 2),
        "pv_terminal": round(pv_terminal, 2),
        "enterprise_value": round(enterprise_value, 2),
        "projected_fcf": projected,
    }


def format_dcf_report(result: dict) -> str:
    lines = [
        "DCF Summary (USD millions)",
        f"- Base FCF: {result['base_fcf']}",
        f"- WACC: {result['wacc_pct']}% | Terminal growth: {result['terminal_growth_pct']}%",
        f"- PV explicit period: {result['pv_explicit']}",
        f"- PV terminal value: {result['pv_terminal']}",
        f"- Enterprise value: {result['enterprise_value']}",
        "",
        "Explicit forecast:",
    ]
    for row in result["projected_fcf"]:
        lines.append(
            f"  Year {row['year']}: FCF {row['fcf']} "
            f"(growth {row['growth']*100:.1f}%, PV {row['pv']})"
        )
    return "\n".join(lines)
