def ai_analysis(correlated_list):
    analysis = []

    for item in correlated_list:
        port = item["port"]
        risk = item["calculated_risk"]

        explanation = (
            f"Port {port} shows a risk score of {risk}. "
            "If exploitable, an attacker might abuse weak configurations. "
            "Pseudo-code concept: check for service version → send malformed input → observe crash (non-executable)."
        )

        remediation = (
            "Apply patches, enforce strong authentication, disable unused services, "
            "and implement firewall rules to restrict port exposure."
        )

        analysis.append({
            "port": port,
            "risk_score": risk,
            "ai_explanation": explanation,
            "remediation": remediation
        })

    return analysis
