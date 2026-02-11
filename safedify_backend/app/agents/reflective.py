"""AI Reflective / Explainability Agent.

Provides AI-powered safety insights by analysing risk, incident, and
environmental data.  When no OpenAI key is configured the agent falls back
to a deterministic rule-based engine so the endpoint never fails.
"""

from __future__ import annotations

from typing import Any, Dict, List

from sqlalchemy.orm import Session

from app.config import settings
from app.models.environmental import EnvironmentalReading
from app.models.incident import Incident
from app.models.risk import RiskAssessment


# ---------------------------------------------------------------------------
# Rule-based fallback
# ---------------------------------------------------------------------------

def _rule_based_analysis(
    risks: List[RiskAssessment],
    incidents: List[Incident],
    readings: List[EnvironmentalReading],
) -> Dict[str, Any]:
    """Deterministic analysis when no LLM is available."""
    insights: List[str] = []

    # Risk insights
    high_risks = [r for r in risks if r.risk_score and r.risk_score >= 15]
    if high_risks:
        insights.append(
            f"There are {len(high_risks)} high-risk assessments (score >= 15) that require immediate attention."
        )
    open_risks = [r for r in risks if r.status == "open"]
    if open_risks:
        insights.append(f"{len(open_risks)} risk assessments remain open and unmitigated.")

    # Incident insights
    critical = [i for i in incidents if i.severity == "critical"]
    if critical:
        insights.append(
            f"{len(critical)} critical incidents have been reported. Ensure root-cause analysis is completed."
        )
    unresolved = [i for i in incidents if i.status in ("reported", "investigating")]
    if unresolved:
        insights.append(f"{len(unresolved)} incidents are still unresolved.")

    # Environmental insights
    non_compliant = [e for e in readings if not e.is_compliant]
    if non_compliant:
        insights.append(
            f"{len(non_compliant)} environmental readings are outside compliance thresholds."
        )

    if not insights:
        insights.append("All safety indicators are within acceptable parameters. Keep up the good work!")

    return {
        "mode": "rule_based",
        "insights": insights,
        "summary": {
            "total_risks": len(risks),
            "high_risks": len(high_risks) if high_risks else 0,
            "total_incidents": len(incidents),
            "critical_incidents": len(critical) if critical else 0,
            "non_compliant_readings": len(non_compliant) if non_compliant else 0,
        },
    }


# ---------------------------------------------------------------------------
# LLM-powered analysis (optional)
# ---------------------------------------------------------------------------

def _build_prompt(
    risks: List[RiskAssessment],
    incidents: List[Incident],
    readings: List[EnvironmentalReading],
) -> str:
    """Build a prompt summarising the current safety posture."""
    lines = [
        "You are a Health, Safety & Environment (HSE) expert AI assistant.",
        "Analyse the following data and provide actionable safety insights.\n",
        f"== Risk Assessments ({len(risks)}) ==",
    ]
    for r in risks[:20]:
        lines.append(
            f"- [{r.status}] {r.title} | score={r.risk_score} | category={r.category}"
        )

    lines.append(f"\n== Incidents ({len(incidents)}) ==")
    for i in incidents[:20]:
        lines.append(f"- [{i.status}] {i.title} | severity={i.severity} | type={i.incident_type}")

    lines.append(f"\n== Environmental Readings ({len(readings)}) ==")
    for e in readings[:20]:
        compliant_str = "compliant" if e.is_compliant else "NON-COMPLIANT"
        lines.append(f"- {e.parameter}={e.value}{e.unit} @ {e.location} [{compliant_str}]")

    lines.append(
        "\nProvide a concise JSON response with keys: insights (list of strings), "
        "recommendations (list of strings), overall_risk_level (low/medium/high/critical)."
    )
    return "\n".join(lines)


async def _llm_analysis(
    risks: List[RiskAssessment],
    incidents: List[Incident],
    readings: List[EnvironmentalReading],
) -> Dict[str, Any]:
    """Call OpenAI (or compatible) LLM for deeper analysis."""
    try:
        import json as _json

        from openai import OpenAI

        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        prompt = _build_prompt(risks, incidents, readings)
        response = client.chat.completions.create(
            model=settings.LLM_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
        )
        content = response.choices[0].message.content or ""
        # Try to parse JSON from the response
        try:
            parsed = _json.loads(content)
        except _json.JSONDecodeError:
            parsed = {"raw_response": content}
        return {"mode": "llm", **parsed}
    except Exception as exc:
        # Graceful degradation – return rule-based if LLM fails
        result = _rule_based_analysis(risks, incidents, readings)
        result["llm_error"] = str(exc)
        return result


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

async def analyse_safety_posture(db: Session) -> Dict[str, Any]:
    """Main entry point – returns AI-powered or rule-based safety insights."""
    risks = db.query(RiskAssessment).all()
    incidents = db.query(Incident).all()
    readings = db.query(EnvironmentalReading).all()

    if settings.OPENAI_API_KEY:
        return await _llm_analysis(risks, incidents, readings)
    return _rule_based_analysis(risks, incidents, readings)
