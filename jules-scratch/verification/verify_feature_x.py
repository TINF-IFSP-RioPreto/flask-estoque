from playwright.sync_api import sync_playwright, Page, expect

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    try:
        # Navigate to the app
        page.goto("http://127.0.0.1:5000/")

        # Add a category
        page.get_by_role("link", name="Add Category").click()
        expect(page).to_have_url("http://127.0.0.1:5000/add_category")
        page.get_by_placeholder("Category name").fill("Test Category")
        page.get_by_role("button", name="Submit").click()
        expect(page).to_have_url("http://127.0.0.1:5000/")

        # Add a product
        page.get_by_role("link", name="Add Product").click()
        expect(page).to_have_url("http://127.0.0.1:5000/add_product")
        page.get_by_placeholder("Product name").fill("Test Product")
        page.get_by_placeholder("Product description").fill("This is a test product.")
        page.get_by_placeholder("Product quantity").fill("10")
        page.get_by_label("Category").select_option(label="Test Category")
        page.get_by_role("button", name="Submit").click()
        expect(page).to_have_url("http://127.0.0.1:5000/")

        # Verify the product is on the index page using a more specific locator
        product_row = page.get_by_role("row").filter(has_text="Test Product")
        expect(product_row).to_be_visible()
        expect(product_row.get_by_text("Test Category")).to_be_visible()
        expect(product_row.get_by_role("cell", name="10", exact=True)).to_be_visible()

        # Take a screenshot
        page.screenshot(path="jules-scratch/verification/verification.png")

    finally:
        browser.close()

with sync_playwright() as playwright:
    run(playwright)