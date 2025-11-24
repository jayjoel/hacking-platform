import json
from modules.osint import run_osint
from modules.correlate import correlate_findings
from modules.verify import safe_verify
from modules.ai_module import ai_analysis


def save_results(data):
    with open("reports/results.json", "w") as f:
        json.dump(data, f, indent=4)


def main():
    print("\n=== Automated OSINT & Safe Verification System ===\n")

    target = input("Enter target (IP/Domain/CIDR/ASN/Org): ")

    print("\n[1] Running OSINT Collection...")
    osint_data = run_osint(target)

    print("\n[2] Correlating Findings...")
    correlated_results = correlate_findings(osint_data)

    print("\n[3] Running Safe Verification on Lab Targets...")
    verification_results = safe_verify(correlated_results)

    print("\n[4] Running AI Classification & Remediation...")
    ai_results = ai_analysis(correlated_results)

    final_output = {
        "target": target,
        "osint": osint_data,
        "correlated": correlated_results,
        "verification": verification_results,
        "ai_results": ai_results
    }

    save_results(final_output)

    print("\nAnalysis complete! Results saved to: reports/results.json")
    print("Verification logs saved to: logs/verification.log\n")


if __name__ == "__main__":
    main()
