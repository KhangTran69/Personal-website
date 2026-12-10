"""Verify a built portfolio with Chromium at a mobile viewport."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import expect, sync_playwright


def check(site_url):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page(viewport={"width": 390, "height": 844}, reduced_motion="reduce")
        page.route("**/*", lambda route: route.continue_() if route.request.url.startswith(site_url) else route.abort())
        page.goto(site_url)
        menu = page.get_by_role("button", name="Toggle navigation menu")
        navigation = page.locator("#site-nav")
        expect(menu).to_have_attribute("aria-expanded", "false")
        expect(navigation).to_be_hidden()
        menu.press("Enter")
        expect(menu).to_have_attribute("aria-expanded", "true")
        expect(navigation).to_be_visible()
        navigation.get_by_role("link", name="Projects", exact=True).click()
        expect(menu).to_have_attribute("aria-expanded", "false")
        expect(navigation).to_be_hidden()
        expect(page.get_by_role("heading", name="Projects", exact=True)).to_be_in_viewport()

        cards = page.locator("#projects .project-card")
        expect(cards.nth(0).get_by_role("heading", name="FlowOps")).to_be_visible()
        expect(cards.nth(1).get_by_role("heading", name="PoPify")).to_be_visible()
        for index, repository in enumerate(("flowops", "popify", "it-help-desk")):
            expect(cards.nth(index).get_by_role("link", name="View on GitHub")).to_have_attribute(
                "href", f"https://github.com/KhangTran69/{repository}"
            )

        menu.click()
        with page.expect_download() as download:
            navigation.get_by_role("link", name="Resume").click()
        with download.value.path().open("rb") as pdf:
            assert pdf.read(5) == b"%PDF-", "The résumé link must download a PDF."
        browser.close()


if __name__ == "__main__":
    site = Path(__file__).resolve().parents[1]
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(site))) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            check(f"http://127.0.0.1:{server.server_port}/")
        finally:
            server.shutdown()
            thread.join()
    print("Mobile navigation, featured project links, and résumé download passed.")
