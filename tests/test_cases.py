from pages.signup_page import SignupPage
from pages.w3schools import W3SchoolsPage


def test_user_can_see_search_input(page, context):
    w3 = W3SchoolsPage(page)

    # Step 1: Open Tryit page
    w3.open_tryit_page()

    # Step 2 & 3: Click link → new tab opens
    new_page = w3.click_visit_w3schools_link(context)
    new_page.wait_for_load_state("domcontentloaded")

    # Step 4: Assert search textbox on new tab
    w3_new_tab = W3SchoolsPage(new_page)
    w3_new_tab.assert_search_textbox_visible()

    print("✅ Successfully verified search option - Test Case - 01 PASS")


def test_click_me_opens_new_tab_and_shows_signup(page, context):
    signup = SignupPage(page)

    # Step 1: Open URL
    signup.open_home_page()

    # Step 2: Click "Click me" → new tab opens
    new_page = signup.click_click_me_button(context)
    new_page.wait_for_load_state("domcontentloaded")

    # Step 3: Assert "Sign Up" button is visible on new tab
    signup.assert_sign_up_button_visible(new_page)

    print("✅ Successfully verified Sign Up button Test Case - 02 PASS")
