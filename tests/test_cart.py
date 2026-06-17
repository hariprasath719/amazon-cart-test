import pytest
from pages.base_page import BasePage
from pages.cart_page import CartPage
from pages.product_page import ProductPage
from util.yaml_util import load_test_data
from util.logger import get_logger
cart_test_data = load_test_data("data/yaml/cart_test.yaml")
logger = get_logger()

@pytest.mark.cart_test
@pytest.mark.parametrize("data", cart_test_data["Products"])
def test_cart(page, data):
    base_page = BasePage(page)
    base_page_title = base_page.get_title()
    logger.info(f"Starting test for {data['Product Name']} with quantity {data['Quantity']} and expected price {data['Expected Price']}")

    prd_page = base_page.search_product(data['Product Name'], data['Keyword'])
    product_page = ProductPage(page=prd_page)
    product_page_title = product_page.get_title()

    assert product_page_title != base_page_title, "Title assertion failed for product page"
    product_actual_price = product_page.get_price()
    assert product_actual_price == data['Expected Price'], \
        f"Price mismatch for {data['Product Name']}. Expected: {data['Expected Price']}, Actual: {product_actual_price}"

    product_page.add_quantity(data['Quantity'])
    logger.info(f"Added {data['Quantity']} of {data['Product Name']} to cart at price {product_actual_price} each, total expected: {product_actual_price*data['Quantity']}")
    product_page.add_to_cart()
    logger.info(f"Product {data['Product Name']} added to cart. Navigating to cart page.")
    cart_page = CartPage(page=prd_page)
    cart_page_title = cart_page.get_title()
    assert cart_page_title not in [product_page_title, base_page_title], "Title assertion failed for cart page"
    assert (product_actual_price*data['Quantity']) == cart_page.get_cart_sub_total(), \
        f"Subtotal mismatch in cart. Expected: {product_actual_price*data['Quantity']}, Actual: {cart_page.get_cart_sub_total()}"
    cart_page.go_to_cart()
    quantity = cart_page.get_cart_item_qty(product_name=data['Product Name'])
    assert quantity == data['Quantity']
    logger.info(f"Test passed for {data['Product Name']} with quantity {data['Quantity']} and price {product_actual_price}")









