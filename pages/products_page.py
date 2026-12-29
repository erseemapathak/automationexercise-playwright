class ProductsPage:
    def __init__(self, page):
        self.page = page
        self.search_box = page.locator("#search_product")
        self.search_button = page.locator("#submit_search")
        self.heading = page.locator(".features_items h2.title")
        self.products = page.locator(".features_items .product-image-wrapper")

    def open(self):
        self.page.goto("/products")    
        
    def search(self, text):
        self.search_box.fill(text)
        self.search_button.click()


    # add open() here: go to "/products"
    # add search(text) here: fill the box, click the button