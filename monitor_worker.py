"""CyberLord scheduled monitoring worker; deploy as a persistent worker service."""
import argparse
import os, time, logging
from app import app, run_due_monitoring_checks
logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
log = logging.getLogger("cyberlord-monitor")
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run CyberLord domain monitoring")
    parser.add_argument("--once", action="store_true", help="Process due checks once and exit")
    args = parser.parse_args()
    if args.once:
        log.info("CyberLord monitoring one-shot run started")
        with app.app_context():
            run_due_monitoring_checks(batch_size=10)
        log.info("CyberLord monitoring one-shot run completed")
    else:
        log.info("CyberLord monitoring persistent worker started")
        while True:
            try:
                with app.app_context():
                    run_due_monitoring_checks(batch_size=10)
            except Exception:
                log.exception("Monitoring worker loop failed")
            time.sleep(max(30, int(os.getenv("MONITOR_POLL_SECONDS", "60"))))
