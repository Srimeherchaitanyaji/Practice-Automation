import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

# Base URL and Selenium Grid Hub URL - read from environment variables
BASEURL = os.environ.get("BASEURL", "https://rahulshettyacademy.com/AutomationPractice/")
SELENIUM_GRID_HUB = os.environ.get("SELENIUM_GRID_HUB", "http://localhost:4444/wd/hub")

@pytest.fixture(scope="class", params=[
    ("chrome", "windows"),
    ("firefox", "windows"),
    ("chrome", "linux"),
    ("firefox", "linux"),
    # Add more combinations if needed, e.g., macOS, different versions
])
def initiate_driver(request):
    browser, platform = request.param
    bs_browser = browser.capitalize()

    # Set browser options
    if bs_browser == "Chrome":
        options = ChromeOptions()
    elif bs_browser == "Firefox":
        options = FirefoxOptions()
    else:
        raise ValueError(f"Unsupported browser: {bs_browser}")

    # Set capabilities for Selenium Grid
    capabilities = {
        "browserName": bs_browser,
        "platformName": platform.capitalize(),  # depends on your Selenium Grid setup
        "browserVersion": "latest",
        # Add any specific capabilities needed for your Selenium Grid environment
    }

    for key, value in capabilities.items():
        options.set_capability(key, value)

    print(f"[DEBUG] Starting session at {SELENIUM_GRID_HUB} with browser={bs_browser}, platform={platform}")
    driver = webdriver.Remote(command_executor=SELENIUM_GRID_HUB, options=options)
    driver.get(BASEURL)
    request.cls.driver = driver

    yield driver

    try:
        driver.quit()
    except Exception:
        pass

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = getattr(item.instance, "driver", None)
        if driver:
            screenshots_dir = os.path.join("Reports", "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)
            screenshot_path = os.path.join(screenshots_dir, f"{item.name}.png")
            try:
                driver.save_screenshot(screenshot_path)
                print(f"[conftest] Saved failure screenshot: {screenshot_path}")
            except Exception as e:
                print(f"[conftest] Could not save screenshot: {e}")

