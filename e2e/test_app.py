# Import the tools needed to test the website
from playwright.sync_api import Page, expect


# Test that the main heading is visible
def test_heading(page: Page):

    # Open the website in the browser
    page.goto("http://localhost:5173/")

    # Check that the main heading appears on the page
    expect(page.get_by_role("heading", name="Busy Mommie Planner")).to_be_visible()