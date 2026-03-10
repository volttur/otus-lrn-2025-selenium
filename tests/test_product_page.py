import pytest
from page_objects.product_page import ProductPage
import re


@pytest.mark.parametrize("price", [1202])
def test_product_page(get_browser, get_url, price):
    ProductPage(get_browser).browser_start(
        f"{get_url}/en-gb/product/laptop-notebook/macbook-air"
    )

    title = ProductPage(get_browser).find_title()
    cost = ProductPage(get_browser).find_cost()
    add_to_cart_btn = ProductPage(get_browser).find_add_to_cart_btn()
    ProductPage(get_browser).click_review_tab()
    continue_review_btn = ProductPage(get_browser).find_continue_review_btn()
    imgs = ProductPage(get_browser).find_product_imgs()

    assert title.text == "MacBook Air", "The title is incorrect"
    assert cost is not None, "There is no such element like a price tag"
    assert int(re.sub(r"[,.$]", "", cost.text)) / 100 == price, "Price is different"
    assert add_to_cart_btn is not None, "There is no such element like cart btn"
    assert continue_review_btn is not None, "There is no review btn"
    assert len(imgs) > 0, "There are no any images on the page"
