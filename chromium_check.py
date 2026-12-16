
# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright"]
# ///

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)

    print("Chromium launched successfully!")
    print("Browser version:", browser.version)

    browser.close()

print("Chromium diagnostic completed!")
