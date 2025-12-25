
from playwright.sync_api import Page, BrowserContext
from locators.signup_locators import SignupLocators

class SignupPage:
    def __init__(self, page: Page):
        self.page = page

    def open_home_page(self):
        self.page.goto(
            "https://v0-button-to-open-v0-home-page-h5dizpkwp.vercel.app/"
        )

    def click_click_me_button(self, context: BrowserContext):
        with context.expect_page() as new_page_info:
            self.page.get_by_role(
                SignupLocators.CLICK_ME_BUTTON[1],
                name=SignupLocators.CLICK_ME_BUTTON[2]["name"],
            ).click()

        new_page = new_page_info.value
        new_page.wait_for_load_state("domcontentloaded")
        return new_page

    def assert_sign_up_button_visible(self, page: Page):
        sign_up_button = page.get_by_role(
            SignupLocators.SIGN_UP_BUTTON[1],
            name=SignupLocators.SIGN_UP_BUTTON[2]["name"],
        )
        assert sign_up_button.is_visible(), "Sign Up button is not visible"
