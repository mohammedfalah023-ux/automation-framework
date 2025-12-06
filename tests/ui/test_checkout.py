import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_checkout_info(driver):
    login = LoginPage(driver)
    login.load()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.is_loaded()

    inventory.add_first_item_to_cart()  # add item
    inventory.go_to_cart()               # navigate to cart page

    cart = CartPage(driver)
    cart.go_to_checkout()               # click checkout

    checkout = CheckoutPage(driver)
    checkout.fill_info("John", "Doe", "12345")
