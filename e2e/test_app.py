# Import the tools needed to test the website
from playwright.sync_api import Page, expect


# Test that the welcome heading is visible
def test_heading(page: Page):

    # Open the planner in the browser
    page.goto("http://localhost:5173/")

    # Check that the welcome heading appears
    expect(page.get_by_role("heading", name="Welcome to Your Family Planner")).to_be_visible()



def test_add_button(page):
    # Open the webpage
    page.goto("http://localhost:5173/")

   # Click the Open Planner button to enter the planner
    page.get_by_role("button", name="Open Planner").click()

    # Check that the Add Task button is visible
    expect(page.get_by_role("button", name="Add Task")).to_be_visible()

def test_task_input(page):
    # Open the webpage.
    page.goto("http://localhost:5173/")

    # Click Open Planner to enter the planner.
    page.get_by_role("button", name="Open Planner").click()

    # Find the input by its placeholder and check that it is visible.
    expect(page.get_by_placeholder("Enter task")).to_be_visible()  

