import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import re


@pytest.mark.parametrize("price", [1202])
def test_product_page(get_browser, get_url, price):
    browser = get_browser
    url = get_url
    browser.get(f"{url}/en-gb/product/laptop-notebook/macbook-air")

    title = browser.find_element(
        By.XPATH, "//div[@id='content']//div[@class='col-sm']//h1"
    )
    cost = browser.find_element(
        By.XPATH, "//div[@id='content']//span[@class='price-new']"
    )
    add_to_cart_btn = browser.find_element(By.XPATH, "//button[@id='button-cart']")
    review_tab = browser.find_element(By.XPATH, "//li//a[@href='#tab-review']")
    browser.execute_script("arguments[0].click();", review_tab)
    continue_review_btn = WebDriverWait(browser, 3).until(
        EC.visibility_of_element_located((By.XPATH, "//button[@id='button-review']"))
    )
    imgs = browser.find_elements(
        By.XPATH,
        "//div[@class='image magnific-popup']//img[contains(@class, 'img-thumbnail')]",
    )
    assert title is not None, "There is no such element like an article"
    assert title.text == "MacBook Air", "The title is incorrect"
    assert cost is not None, "There is no such element like a price tag"
    assert int(re.sub(r"[,.$]", "", cost.text)) / 100 == price, "Price is different"
    assert add_to_cart_btn is not None, "There is no such element like cart btn"
    assert continue_review_btn is not None, "There is no review btn"
    assert len(imgs) > 0, "There are no any images on the page"
