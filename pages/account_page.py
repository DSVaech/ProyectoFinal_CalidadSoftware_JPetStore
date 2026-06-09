from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AccountPage(BasePage):
    MY_ACCOUNT_LINK = (By.LINK_TEXT, "My Account")

    def open_my_account(self) -> None:
        self.click(self.MY_ACCOUNT_LINK)

    def is_account_page_visible(self) -> bool:
        return self.any_text_present(["User Information", "Account Information", "Profile Information"])
