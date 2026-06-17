
class ProductPage:
    def __init__(self, page):
        self.page = page
    def add_to_cart(self):
        self.page.get_by_role("button", name="Add to Cart").last.click()
        self.page.wait_for_load_state("domcontentloaded")
    def add_quantity(self, quantity):
        qty_locator = self.page.get_by_role("combobox", name="Quantity:")
        qty_locator.scroll_into_view_if_needed()
        qty_locator.select_option(str(quantity))
    def get_price(self):
        price_text = self.page.locator('#apex_desktop').locator('.a-price-whole').inner_text()
        price_text = int(price_text.strip().replace(',', ''))
        return price_text if price_text else None
    def get_title(self):
        self.page.wait_for_load_state('networkidle')
        return self.page.title()
