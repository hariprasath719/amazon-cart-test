class CartPage:
    def __init__(self, page):
        self.page = page

    def get_title(self):
        return self.page.title()

    def go_to_cart(self):
        self.page.get_by_role("link", name="Go to Cart").first.click()

    def get_cart_sub_total(self):
        cart_sub_totl = (self.page.locator('#sw-subtotal').
         filter(has=self.page.get_by_role("heading", name="Cart subtotal: ")).
         locator('.a-price-whole').inner_text())
        output = int(cart_sub_totl.strip().replace(',', '').replace('.', ''))
        return output

    def get_cart_item_qty(self, product_name):
        cart_item = self.page.get_by_role('list', name='Shopping Cart').locator('.sc-list-item-content-inner').filter(has=self.page.get_by_role('heading', name=product_name))
        quantity = cart_item.locator('[data-action="quantity"]').locator('[data-a-selector="inner-value"]').inner_text()
        return int(quantity.strip())