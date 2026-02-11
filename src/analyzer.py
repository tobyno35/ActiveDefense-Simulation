import collections
import re
import os

# Resolve paths
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
LOG_FILE = os.path.join(PROJECT_ROOT, "logs/access_attempts.log")
SUMMARY_FILE = os.path.join(PROJECT_ROOT, "logs/threat_summary.txt")

def analyze_logs():
    if not os.path.exists(LOG_FILE):
        print(f"[!] Log file not found at {LOG_FILE}")
        return

    with open(LOG_FILE, 'r') as f:
        logs = f.readlines()

    total_attempts = 0
    ips = collections.Counter()
    payloads = []

    for line in logs:
        if "[THREAT_DETECTED]" in line:
            total_attempts += 1
            # Extract IP
            ip_match = re.search(r'Inbound connection from (\d+\.\d+\.\d+\.\d+)', line)
            if ip_match:
                ips[ip_match.group(1)] += 1
            
            # Extract Hex Payload
            if "Payload from" in line:
                payload_match = re.search(r'Payload from .*?: (.*)', line)
                if payload_match:
                    payloads.append(payload_match.group(1))

    # Generate Summary
    report = [
        "==========================================",
        "   ACTIVE DEFENSE THREAT SUMMARY REPORT   ",
        "==========================================",
        f"Generated on: {os.popen('date').read().strip()}",
        f"Total Intrusion Attempts: {total_attempts}",
        "------------------------------------------",
        "Top Attacking IP Addresses:",
    ]
    
    for ip, count in ips.most_common(5):
        report.append(f" - {ip}: {count} attempts")

    report.append("------------------------------------------")
    report.append("Recent Payloads (Hex):")
    for p in payloads[-3:]:
        report.append(f" [+] {p[:50]}...")
    
    report.append("==========================================")

    # Write to file
    with open(SUMMARY_FILE, 'w') as f:
        f.write("\n".join(report))
    
    print("\n".join(report))
    print(f"\n[+] Professional summary saved to: {SUMMARY_FILE}")

if __name__ == "__main__":
    analyze_logs()
