import os
import sys
import subprocess

from dotenv import load_dotenv

load_dotenv()

class TestRunner:
    def __init__(self):
        # Your Selenium Grid Hub URL
        self.hub_url = os.getenv("SELENIUM_GRID_HUB")
        if not self.hub_url:
            print("[Runner ERROR] SELENIUM_GRID_HUB is not set.")
            sys.exit(1)
        # Path to your test script(s)
        self.test_path = "Tests/test_practicepage.py"
        # Optional: report output
        self.report_path = "Reports/report.html"

        self.cmd = [
            "pytest",
            "-v",
            self.test_path,
            "--html=" + self.report_path
        ]

    def run_tests(self):
        env = os.environ.copy()
        env["SELENIUM_GRID_HUB"] = self.hub_url
        print(f"[Runner DEBUG] SELENIUM_GRID_HUB={env.get('SELENIUM_GRID_HUB')}")
        result = subprocess.run(self.cmd, env=env)
        sys.exit(result.returncode)

if __name__ == "__main__":
    test_runner = TestRunner()
    test_runner.run_tests()
