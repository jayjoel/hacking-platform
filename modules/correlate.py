import re

def correlate_findings(data):
    correlated = []

    # First try Shodan results
    matches = data["shodan"].get("matches", [])

    # If Shodan returned nothing, use fallback Nmap
    if not matches:
        nmap_output = data["fallback_scan"]["nmap_fallback"]

        # Extract ports like: "80/tcp open http"
        port_lines = re.findall(r"(\d{1,5})/tcp\s+open\s+(\S+)", nmap_output)

        for port, service in port_lines:
            correlated.append({
                "port": int(port),
                "product": service,
                "calculated_risk": 5  # default risk
            })

        return correlated

    # Use Shodan if available
    for entry in matches:
        port = entry.get("port")
        product = entry.get("product", "unknown")
        risk = 5

        correlated.append({
            "port": port,
            "product": product,
            "calculated_risk": risk
        })

    return correlated
