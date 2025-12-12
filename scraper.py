#!/usr/bin/env python3
"""
Simple Playwright script to open privacy.net analyzer page.
"""
from playwright.sync_api import sync_playwright
import time


def main():
    """Open the privacy.net analyzer page."""
    url = "https://privacy.net/analyzer/#accordion"
    
    print(f"Opening {url}...")
    
    with sync_playwright() as p:
        # Launch browser in visible mode
        browser = p.chromium.launch(headless=False)
        
        # Create context with Windows User-Agent and headers
        context = browser.new_context(
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            extra_http_headers={
                'sec-ch-ua-platform': '"Windows"',
                'sec-ch-ua': '"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
                'sec-ch-ua-mobile': '?0',
            }
        )
        page = context.new_page()
        
        # Navigate to the page
        print("Loading page...")
        page.goto(url, wait_until="networkidle", timeout=30000)
        
        print("Page loaded successfully!")
        print(f"Title: {page.title()}")
        
        # Click the "Start Test" button
        print("Clicking 'Start Test' button...")
        start_button = page.locator('a.start-test-button.button')
        start_button.click()
        print("Start Test button clicked!")
        
        # Wait 10 seconds
        print("Waiting 10 seconds...")
        time.sleep(10)
        
        # Click the "Browser Capability Test" tab
        print("Clicking 'Browser Capability Test' tab...")
        # Find the tab that contains "4. Browser Capability Test"
        capability_tab = page.locator('div.tab-title:has-text("4. Browser Capability Test")')
        capability_tab.click()
        print("Browser Capability Test tab clicked!")
        
        # Keep the browser open
        print("Browser will stay open. Press Ctrl+C to close.")
        try:
            # Keep the script running indefinitely
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nClosing browser...")
            context.close()
            browser.close()
            print("Browser closed.")


if __name__ == "__main__":
    main()

