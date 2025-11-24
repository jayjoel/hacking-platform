import subprocess
from datetime import datetime
import os

LOGFILE = "logs/verification.log"


def ensure_log_file():
    os.makedirs("logs", exist_ok=True)
    if not os.path.exists(LOGFILE):
        open(LOGFILE, "w").close()


def log(message):
    ensure_log_file()
    with open(LOGFILE, "a") as f:
        f.write(f"{datetime.now()} - {message}\n")


def safe_verify(correlated_list):
    ensure_log_file()
    results = []

    if not correlated_list:
        log("No correlated results → nothing to verify.")
        return results

    for item in correlated_list:
        port = item["port"]
        log(f"Running safe verification on port {port}")

        cmd = ["nmap", "-sV", "-Pn", "-p", str(port), "127.0.0.1"]

        try:
            output = subprocess.check_output(cmd, stderr=subprocess.STDOUT).decode()
            results.append({port: output})
            log(output)
        except:
            results.append({port: "Verification failed"})
            log("Verification failed")

    return results
