from playwright.sync_api import expect
from locators.w3schools_locators import W3SchoolsLocators

class W3SchoolsPage:
    def __init__(self, page):
        self.page = page

    def open_tryit_page(self):
        self.page.goto(
            "https://www.w3schools.com/html/tryit.asp?filename=tryhtml_links_target",
            wait_until="domcontentloaded"
        )

    def click_visit_w3schools_link(self, context):
        # Switch to iframe
        frame = self.page.frame_locator(W3SchoolsLocators.RESULT_IFRAME)

        # Click link and capture new tab
        with context.expect_page() as new_page_info:
            frame.get_by_role(
                W3SchoolsLocators.VISIT_W3SCHOOLS_ROLE,
                name=W3SchoolsLocators.VISIT_W3SCHOOLS_NAME
            ).click()

        return new_page_info.value

    def assert_search_textbox_visible(self):
        search_box = self.page.get_by_role(
            W3SchoolsLocators.SEARCH_TEXTBOX_ROLE,
            name=W3SchoolsLocators.SEARCH_TEXTBOX_NAME
        )

        expect(search_box).to_be_visible()
        expect(search_box).to_be_enabled()
