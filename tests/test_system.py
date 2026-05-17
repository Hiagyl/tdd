# tests/test_system.py
import pytest
from playwright.sync_api import expect

@pytest.mark.usefixtures('live_server')
def test_user_story_1_add_book(page, live_server):
    """
    User Story 1: As a reader, I want to add a new book with a title and author.
    """
    page.goto(live_server.url())

    # Fill out form fields
    page.fill("#title", "Neuromancer")
    page.fill("#author", "William Gibson")
    page.click("#add-book-btn")

    # Assert that the newly added book is rendered into the catalog list view
    expect(page.locator("#book-list")).to_contain_text("Neuromancer")


@pytest.mark.usefixtures('live_server')
def test_user_story_2_view_list(page, live_server):
    """
    User Story 2: As a librarian, I want to view a list of all saved books.
    """
    page.goto(live_server.url())

    # Assert that the catalog container DOM layout exists and is visible
    expect(page.locator("#book-list")).to_be_visible()


@pytest.mark.usefixtures('live_server')
def test_user_story_3_persistent_content_load(page, live_server):
    """
    User Story 3: As a returning user, I want the system to automatically load 
    and display my previously saved book collection upon opening the application.
    """
    # Step 1: Access page and seed an initial baseline book into the runtime session
    page.goto(live_server.url())
    page.fill("#title", "The Hobbit")
    page.fill("#author", "J.R.R. Tolkien")
    page.click("#add-book-btn")
    
    # Verify it was added successfully in the current session view
    expect(page.locator("#book-list")).to_contain_text("The Hobbit")

    # Step 2: Hard reload/revisit to simulate opening a brand new browser session
    page.goto(live_server.url())

    # Step 3: FAIL TRIGGER. This fails because the UI html currently hardcodes 
    # "1984" into the DOM layout directly, masking the true empty/dynamic 
    # array returns on reload before async execution overrides it.
    expect(page.locator("#book-list")).to_contain_text("The Hobbit")
    expect(page.locator("#book-list")).not_to_contain_text("1984 by George Orwell")