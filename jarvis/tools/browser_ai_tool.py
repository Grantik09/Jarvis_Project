from playwright.sync_api import sync_playwright


def open_google():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://google.com")

        page.wait_for_timeout(3000)

        input("Press Enter to close browser...")

        browser.close()


def search_google(query):

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://google.com")

        page.fill('textarea[name="q"]', query)

        page.keyboard.press("Enter")

        page.wait_for_timeout(4000)

        input("Press Enter to close browser...")

        browser.close()


def search_youtube(query):

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://youtube.com")

        page.fill('input[name="search_query"]', query)

        page.keyboard.press("Enter")

        page.wait_for_timeout(4000)

        input("Press Enter to close browser...")

        browser.close()


def read_page_title(url):

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)

        page = browser.new_page()

        page.goto(url)

        title = page.title()

        input("Press Enter to close browser...")

        browser.close()

        return title