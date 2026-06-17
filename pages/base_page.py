from logging import getLogger
from util.config import BASE_URL
logger = getLogger(__name__)

class BasePage:
    def __init__(self, page):
        self.page = page

    def search_product(self, product_name, keyword):
        self.page.goto(BASE_URL)
        if self.page.get_by_role("button", name = "Continue shopping").is_visible() and  self.page.get_by_role("button", name = "Continue shopping").is_enabled():
            self.page.get_by_role("button", name="Continue shopping").is_visible()
        self.page.get_by_role("searchbox", name="Search Amazon.in").fill(keyword) # using role locator as it is more reliable than CSS or XPath
        self.page.get_by_role("button", name="Go").first.click()
        self.page.get_by_role("listitem").get_by_role("heading", name=product_name).first.click()
        with self.page.context.expect_page() as new_page_info:
            logger.info("switching to new page")
        return new_page_info.value

    def get_title(self):
        return self.page.title()

