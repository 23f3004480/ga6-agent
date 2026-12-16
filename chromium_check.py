
# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright"]
# ///

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)

    page = browser.new_page()

    page.set_content("""
        <html>
            <head>
                <title>Playwright Test Page</title>
            </head>
            <body>
                <h1>Browser Navigation Successful</h1>
                <p>GitHub Actions browser test.</p>
            </body>
        </html>
    """)

    print("Page title:", page.title())
    print("Page heading:", page.locator("h1").inner_text())
    print("Page text:", page.locator("p").inner_text())

    browser.close()

print("Browser navigation test completed!")
