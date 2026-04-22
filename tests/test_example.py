def test_title(browser):
    browser.get("https://konflic.github.io/examples/")
    assert "Example" in browser.title
