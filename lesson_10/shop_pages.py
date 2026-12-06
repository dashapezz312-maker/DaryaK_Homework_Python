from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class LoginPage:
    """Страница авторизации."""

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def __init__(self, driver):
        """
        :param driver: WebDriver - экземпляр веб-драйвера
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Ввести имя пользователя: {username}")
    def enter_username(self, username: str) -> None:
        """
        Вводит имя пользователя в поле логина.
        :param username: str - имя пользователя
        :return: None
        """
        username_input = self.wait.until(
            EC.presence_of_element_located(self.USERNAME_INPUT)
        )
        username_input.send_keys(username)

    @allure.step("Ввести пароль")
    def enter_password(self, password: str) -> None:
        """
        Вводит пароль в поле пароля.
        :param password: str - пароль
        :return: None
        """
        password_input = self.wait.until(
            EC.presence_of_element_located(self.PASSWORD_INPUT)
        )
        password_input.send_keys(password)

    @allure.step("Нажать кнопку Login")
    def click_login(self) -> None:
        """
        Нажимает кнопку входа.
        :return: None
        """
        login_button = self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        )
        login_button.click()


class MainPage:
    """Главная страница с товарами."""

    BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    BOLT_TSHIRT = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    ONESIE = (By.ID, "add-to-cart-sauce-labs-onesie")
    CART_BUTTON = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        """
        :param driver: WebDriver - экземпляр веб-драйвера
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    @allure.step("Добавить товар в корзину")
    def add_to_cart(self, locator: tuple) -> None:
        """
        Добавляет товар в корзину по локатору кнопки.
        :param locator: tuple - локатор кнопки добавления товара
        :return: None
        """
        item = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        item.click()

    @allure.step("Перейти в корзину")
    def click_cart(self) -> None:
        """
        Нажимает на иконку корзины.
        :return: None
        """
        cart_button = self.wait.until(
            EC.element_to_be_clickable(self.CART_BUTTON)
        )
        cart_button.click()


class CartPage:
    """Страница корзины."""

    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        """
        :param driver: WebDriver - экземпляр веб-драйвера
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    @allure.step("Нажать Checkout")
    def click_checkout(self) -> None:
        """
        Нажимает кнопку оформления заказа.
        :return: None
        """
        checkout_button = self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        )
        checkout_button.click()


class CheckoutPage:
    """Страница оформления заказа."""

    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    TOTAL_SUM = (By.CLASS_NAME, "summary_total_label")

    def __init__(self, driver):
        """
        :param driver: WebDriver - экземпляр веб-драйвера
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    @allure.step(
        "Заполнить форму: {first_name} {last_name}, индекс {postal_code}"
    )
    def fill_form(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        """
        Заполняет форму данными покупателя.

        :param first_name: str - имя
        :param last_name: str - фамилия
        :param postal_code: str - почтовый индекс
        :return: None
        """
        first_name_input = self.wait.until(
            EC.presence_of_element_located(self.FIRST_NAME_INPUT)
        )
        first_name_input.send_keys(first_name)

        last_name_input = self.wait.until(
            EC.presence_of_element_located(self.LAST_NAME_INPUT)
        )
        last_name_input.send_keys(last_name)

        postal_code_input = self.wait.until(
            EC.presence_of_element_located(self.POSTAL_CODE)
        )
        postal_code_input.send_keys(postal_code)

    @allure.step("Нажать Continue")
    def click_continue(self) -> None:
        """
        Нажимает кнопку продолжения оформления.
        :return: None
        """
        continue_button = self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
        )
        continue_button.click()

    @allure.step("Получить итоговую сумму")
    def get_total(self) -> str:
        """
        Возвращает текст итоговой суммы заказа.
        :return: str - текст с итоговой суммой
        """
        total_element = self.wait.until(
            EC.visibility_of_element_located(self.TOTAL_SUM)
        )
        return total_element.text
