from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_catalogue_page(get_browser, get_url):
    url = get_url
    browser = get_browser
    browser.get(f"{url}/en-gb/catalog/laptop-notebook")

    comparing_btn = browser.find_element(By.XPATH, "//a[@id='compare-total']")
    product_cards = browser.find_elements(By.XPATH, "//div[@class='product-thumb']")
    categories = browser.find_elements(
        By.XPATH, "//div[@id='product-category']//a[@class='list-group-item']"
    )

    comparing_btn.click()
    nothing_to_compare = WebDriverWait(browser, 3).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//div[@id='product-compare']//div[@id='content']//p")
        )
    )
    continue_btn = WebDriverWait(browser, 3).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//div[@id='product-compare']//div[@id='content']//a")
        )
    )
    assert comparing_btn is not None, "Comapring Button is None"
    assert len(product_cards) > 0, "There are no product cards"
    assert len(categories) > 0, "There a no categories"
    assert nothing_to_compare is not None, 'Can\'t get "Nothing to compare" message'
    assert continue_btn is not None, 'Can\'t find "Continue" button'
