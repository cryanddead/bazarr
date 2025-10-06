import re
from playwright.sync_api import sync_playwright, expect

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    try:
        # 1. Arrange: Go to the series page for "The Wire" (series id 1)
        page.goto("http://localhost:5173/series/1")

        # Wait for the page to load and the table to be visible
        expect(page.get_by_text("The Wire")).to_be_visible()

        # 2. Act: Open the subtitle editor
        # Find a subtitle and hover over it to reveal the tools menu
        subtitle_badge = page.get_by_role("button", name="English", exact=True).first
        subtitle_badge.hover()

        # Click the "Edit..." button in the menu
        page.get_by_role("menuitem", name="Edit...").click()

        # 3. Assert: The modal is open
        expect(page.get_by_role("dialog")).to_be_visible()
        expect(page.get_by_role("heading", name="Subtitle Editor")).to_be_visible()

        # 4. Act: Edit the subtitle content
        textarea = page.get_by_role("textbox")
        original_content = textarea.input_value()
        new_content = "1\\n00:00:01,000 --> 00:00:05,000\\nThis is a test subtitle added by Jules.\\n\\n" + original_content
        textarea.fill(new_content)

        # 5. Act: Save the changes
        page.get_by_role("button", name="Save").click()

        # 6. Assert: The modal is closed and a success notification appears
        expect(page.get_by_role("dialog")).not_to_be_visible()
        expect(page.get_by_text("Subtitle saved successfully")).to_be_visible()

        # 7. Re-open the editor to verify the content was saved
        subtitle_badge.hover()
        page.get_by_role("menuitem", name="Edit...").click()
        expect(page.get_by_role("textbox")).to_have_value(new_content)

        # 8. Screenshot: Capture the editor with the new content
        page.screenshot(path="jules-scratch/verification/verification.png")

    finally:
        browser.close()

with sync_playwright() as playwright:
    run(playwright)