from page_objects.catalogue_page import CataloguePage


def test_catalogue_page(get_browser, get_url):
    CataloguePage(get_browser).browser_start(f"{get_url}/en-gb/catalog/laptop-notebook")
    product_cards = CataloguePage(get_browser).find_product_cards()
    categories = CataloguePage(get_browser).find_categories()
    comparing_btn = CataloguePage(get_browser).find_comparing_btn()
    CataloguePage(get_browser).click_comparing_btn()
    nothing_to_compare = CataloguePage(get_browser).find_nothing_to_compare_message()
    continue_btn = CataloguePage(get_browser).find_continue_btn()

    assert comparing_btn is not None, "Comapring Button is None"
    assert len(product_cards) > 0, "There are no product cards"
    assert len(categories) > 0, "There a no categories"
    assert nothing_to_compare is not None, 'Can\'t get "Nothing to compare" message'
    assert continue_btn is not None, 'Can\'t find "Continue" button'
