from playwright.sync_api import expect
from pages.products_page import ProductsPage

def test_product_search(page):
    products = ProductsPage(page)
    products.open()
    products.search("top")
#check that the heading says Searched Products (use ignore_case=True)
    expect(products.heading).to_have_text("Searched Products", ignore_case=True)
#check that the first product is visible
    expect(products.products.first).to_be_visible() 

def test_search_with_no_match(page):   #negative test
    products = ProductsPage(page)
    products.open()
    products.search("zzzznotaproduct")

    expect(products.heading).to_have_text("Searched Products", ignore_case=True)
    expect(products.products).to_have_count(0)