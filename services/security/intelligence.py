import random
import time

class CerberusSecurity:
    def __init__(self):
        print("Cerberus Cybersecurity Intelligence Module Online.")
        self.threat_database = ["malware.gen", "unauthorized_ssh", "sql_injection_attempt"]

    def monitor_traffic(self):
        print("Monitoring system traffic for anomalies...")
        # Simulate traffic monitoring
        if random.random() > 0.8:
            threat = random.choice(self.threat_database)
            print(f"[ALERT] Anomaly Detected: {threat}")
            return {"status": "ALERT", "threat": threat}
        return {"status": "NORMAL"}

    def run_vulnerability_scan(self):
        print("Starting system-wide vulnerability scan...")
        time.sleep(1)
        issues = ["Outdated kernel patch", "Open port 22", "Weak password policy"]
        return {"scan_result": "COMPLETE", "critical_issues": issues}

if __name__ == "__main__":
    sec = CerberusSecurity()
    print(sec.monitor_traffic())
    print(sec.run_vulnerability_scan())
