import os
import json
import shodan
import requests
import subprocess

# === FIXED: Reliable project path resolution ===
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

SHODAN_API_KEY = "YOUR_SHODAN_KEY"
CENSYS_API_ID = "YOUR_CENSYS_ID"
CENSYS_API_SECRET = "YOUR_CENSYS_SECRET"


def fallback_nmap(target):
    """Run a lightweight fallback scan to find open ports."""
    try:
        cmd = ["nmap", "-Pn", "-T4", "--top-ports", "20", target]
        output = subprocess.check_output(cmd, stderr=subprocess.STDOUT).decode()
        return {"nmap_fallback": output}
    except Exception as e:
        return {"nmap_fallback": f"Failed to run fallback scan: {e}"}


def shodan_lookup(target):
    api = shodan.Shodan(SHODAN_API_KEY)
    try:
        return api.search(f"ip:{target}")
    except Exception as e:
        return {"error": "Shodan query failed", "details": str(e)}


def censys_lookup(target):
    try:
        url = f"https://search.censys.io/api/v2/hosts/{target}"
        r = requests.get(url, auth=(CENSYS_API_ID, CENSYS_API_SECRET))
        return r.json()
    except Exception as e:
        return {"error": "Censys query failed", "details": str(e)}


def load_local_feeds():
    """Load darkweb terms and google dorks from the /data folder."""
    try:
        with open(os.path.join(DATA_DIR, "darkweb.json"), "r") as f:
            dark = json.load(f)
    except Exception as e:
        dark = {}
        print(f"[ERROR] Could not load darkweb.json: {e}")

    try:
        with open(os.path.join(DATA_DIR, "google_dorks.json"), "r") as f:
            dorks = json.load(f)
    except Exception as e:
        dorks = {}
        print(f"[ERROR] Could not load google_dorks.json: {e}")

    return dark, dorks


def run_osint(target):
    """Main OSINT workflow."""
    darkweb, google_dorks = load_local_feeds()

    return {
        "shodan": shodan_lookup(target),
        "censys": censys_lookup(target),
        "fallback_scan": fallback_nmap(target),
        "google_dorks": google_dorks.get(target, []),
        "darkweb": darkweb.get(target, [])
    }
