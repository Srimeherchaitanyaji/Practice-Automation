import os
import sys
import subprocess

class TestRunner:
    def __init__(self):
        self.USER = "chaitanyajikomar_L2bqHZ"
        self.KEY = "Y7yqtk8XDn4gpzsPyDPA"
        self.HUB = f"https://{self.USER}:{self.KEY}@hub.browserstack.com/wd/hub"

        self.cmd = [
            "pytest",
            "-v",
            "/Users/admin/practice_automation/Tests/test_practicepage.py",
            "--html=Reports/report.html"
        ]

    def run_tests(self):
    # Create a copy of current env + BrowserStack env vars
        env = os.environ.copy()
        env["BSTACK_USER"] = self.USER
        env["BSTACK_KEY"] = self.KEY
        env["BSTACK_HUB"] = f"https://{self.USER}:{self.KEY}@hub.browserstack.com/wd/hub"
        print(f"[Runner DEBUG] BSTACK_USER={env.get('BSTACK_USER')}, BSTACK_KEY={env.get('BSTACK_KEY')}")
        result = subprocess.run(self.cmd, env=env)
        sys.exit(result.returncode)



if __name__ == "__main__":
    test_runner = TestRunner()
    test_runner.run_tests()
