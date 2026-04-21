from urllib import response

from playwright.sync_api import Playwright

def test_validate_cookies_in_response(playwright:Playwright):
    request_context = playwright.request.new_context()
    response = request_context.get("https://www.google.com/")

    assert response.ok
    assert response.status == 200

    # Extract all cookies
    cookies = request_context.storage_state()["cookies"]

    for c in cookies:
        print("c['name']", c['name'])
        print("c['value']", c['value'])
        print("c['domain']", c["domain"])

    
    # Check particular cookie exist or not
    aec_cookie = None
    for c in cookies:
        if c['name'] == 'AEC':
            aec_cookie = c
            break

    assert aec_cookie is not None

    # Printing details of AEC cookie
    print("Name", aec_cookie['name'])
    print("value", aec_cookie['value'])
    print("domain", aec_cookie['domain'])
    print("path", aec_cookie['path'])
    print("expires", aec_cookie['expires'])