"""B2B SaaS account health, SLA breach, and renewal-risk scoring engine."""

from __future__ import annotations


def score_account_risk(sla_breaches_30d: int, open_p1_tickets: int, weekly_active_pct: float) -> dict:
    risk = 0
    if sla_breaches_30d >= 2:
        risk += 40
    elif sla_breaches_30d == 1:
        risk += 20
    if open_p1_tickets >= 1:
        risk += 35
    if weekly_active_pct < 30.0:
        risk += 25
    tier = "HIGH" if risk >= 60 else ("MEDIUM" if risk >= 30 else "LOW")
    return {"risk_score": risk, "risk_tier": tier}
