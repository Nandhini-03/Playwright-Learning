import base64
from urllib import response

from playwright.sync_api import Playwright
from pytest import param

from tests.apiTesting.test_booking_crud_e2e import request_context


# 1)Basic Auth

# def test_basic_auth(playwright:Playwright):
#     request_context = playwright.request.new_context()

#     # base64.b64encode(b"user:pass") — encodes the bytes user:pass into Base64, producing b'dXNlcjpwYXNz' (bytes).
#     # .decode("utf-8") — converts those bytes to a plain string 'dXNlcjpwYXNz'.
#     credential = base64.b64encode(b"user:pass").decode("utf-8")

#     response = request_context.get("https://httpbin.org/basic-auth/user/pass",
#                                    headers = {"Authorization": f"Basic {credential}"})

#     print("response", response)
#     assert response.ok
#     assert response.status == 200

#     request_context.dispose()


# 2)Bearer Token

# def test_bearer_token_github_auth(playwright:Playwright):
#     request_context = playwright.request.new_context()
#     token = "randomtoken"
#     response = request_context.get("https://api.github.com/user/repos",
#                                    headers={"Authorization": f"Bearer {token}"})
    
#     assert response.ok
#     request_context.dispose()


# 3)API Key Authentication

# def test_api_key_authentication_openweather(playwright:Playwright):
#     request_context = playwright.request.new_context()
#     qparams = {
#         "q": "Delhi",
#         "appid": "apikey"
#     }
#     request_context.get("https://api.openweathermap.org/data/2.5/weather",
#                         param = qparams)
    
#     assert response.ok

#     request_context.dispose()
                        

# OAuth2 Authentication

def test_oauth2_authentication_imgur(playwright:Playwright):
    request_context = playwright.request.new_context()

    # Get client_id and client_secret from website manually
    client_id = "id"
    client_secret = "secret"
    redirect_uri = "https://www.getpostman.com/oauth2/callback"
    grant_type = "authorization_code"
    authorization_code = "code"

    # Send post request to get token
    token_response = request_context.post("https://api.imgur.com/oauth2/token",
                                          form = {
                                              "client_id": client_id,
                                              "client_secret": client_secret,
                                              "grant_type": grant_type,
                                              "code": authorization_code,
                                              "redirect_uri": redirect_uri
                                          })
    
    assert token_response.ok
    token_data = token_response.json()
    access_token = token_data.get("access_token")

    # Use token to make get request
    image_response = request_context.get("https://api.imgur.com/3/account/me/images",
                                         headers = {"Authorization": f"Bearer {access_token}"})
    
    assert image_response.ok

    request_context.dispose()


