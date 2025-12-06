from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    inventory_container = (By.ID, "inventory_container")
    first_add_to_cart = (By.CSS_SELECTOR, "button.btn_inventory")  # first item
    cart_link = (By.CLASS_NAME, "shopping_cart_link")  # top-right cart icon

    def is_loaded(self):
        return self.find_element(self.inventory_container)

    def add_first_item_to_cart(self):
        self.click(self.first_add_to_cart)

    def go_to_cart(self):
        self.click(self.cart_link)
