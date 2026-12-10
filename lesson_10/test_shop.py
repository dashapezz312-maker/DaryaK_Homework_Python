import allure
from selenium import webdriver
from shop_pages import LoginPage, MainPage, CartPage, CheckoutPage


@allure.epic("Интернет-магазин")
@allure.feature("Оформление заказа")
@allure.severity(allure.severity_level.CRITICAL)
class TestShop:
    """Тесты оформления заказа."""

    @allure.id("SHOP-1")
    @allure.story("Покупка товаров")
    @allure.title("Оформление заказа с тремя товарами")
    @allure.description(
        "Авторизация, добавление трёх товаров в корзину, "
        "оформление заказа и проверка итоговой суммы $58.29"
    )
    def test_shop(self):
        """Проверяет полный сценарий покупки и корректность итоговой суммы."""
        driver = webdriver.Firefox()
        driver.maximize_window()
        driver.get("https://www.saucedemo.com/")

        try:
            login_page = LoginPage(driver)
            main_page = MainPage(driver)
            cart_page = CartPage(driver)
            checkout_page = CheckoutPage(driver)

            with allure.step("Авторизация пользователя standard_user"):
                login_page.enter_username("standard_user")
                login_page.enter_password("secret_sauce")
                login_page.click_login()

            with allure.step("Добавление трёх товаров в корзину"):
                main_page.add_to_cart(MainPage.BACKPACK)
                main_page.add_to_cart(MainPage.BOLT_TSHIRT)
                main_page.add_to_cart(MainPage.ONESIE)

            with allure.step("Переход в корзину и начало оформления"):
                main_page.click_cart()
                cart_page.click_checkout()

            with allure.step("Заполнение формы покупателя"):
                checkout_page.fill_form("Мария", "Марьевна", "123456")
                checkout_page.click_continue()

            with allure.step("Проверка итоговой суммы заказа"):
                total_text = checkout_page.get_total()
                assert "$58.29" in total_text, (
                    f"Ожидалась сумма $58.29, получено: {total_text}"
                )
        finally:
            driver.quit()
