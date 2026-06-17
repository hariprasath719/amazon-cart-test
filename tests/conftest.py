import pytest
from playwright.sync_api import sync_playwright
from datetime import datetime
import os
from util.logger import get_logger

logger = get_logger()

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        logger.info("Launching browser for testing...")
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture(scope="function")
def context(browser):
    context = browser.new_context()
    os.makedirs('result/traces', exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    context.tracing.stop(path=f'result/traces/trace_{timestamp}.zip')
    yield context
    context.close()

@pytest.fixture(scope="function")
def page(context):
    page = context.new_page()
    yield page
    page.close()

