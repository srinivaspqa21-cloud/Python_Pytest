import json
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pytest_html
from datetime import datetime
import os
from pytest_html import extras

SCREENSHOT_DIR = "screenshots"
os.makedirs(SCREENSHOT_DIR, exist_ok=True)


@pytest.fixture(scope="session")
def config():
    with open("config.json") as f:
        return json.load(f)


@pytest.fixture(scope="function")
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    yield driver

    # Only take screenshot if test FAILED
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = os.path.join(SCREENSHOT_DIR, f"{request.node.name}_{timestamp}.png")
        driver.save_screenshot(filename)

        # Attach screenshot to pytest-html
        if request.config.pluginmanager.hasplugin("html"):
            extra = getattr(request.node.rep_call, "extra", [])
            extra.append(extras.png(filename))
            request.node.rep_call.extra = extra

    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)



