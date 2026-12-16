# Import the tools needed to test the website
from playwright.sync_api import Page, expect


# Test that the welcome heading is visible
def test_heading(page: Page):

    # Open the planner in the browser
    page.goto("http://localhost:5173/")

    # Check that the welcome heading appears
    expect(page.get_by_role("heading", name="Welcome to Your Family Planner")).to_be_visible()