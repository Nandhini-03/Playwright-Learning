from playwright.sync_api import Playwright

def test_create_booking(playwright:Playwright):
    base_url = "https://restful-booker.herokuapp.com"

    # create request context
    request_context = playwright.request.new_context()

    request_body = {
        "firstname": "Jim",
        "lastname": "Brown",
        "totalprice": 1000,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2025-07-01",
            "checkout": "2025-07-05"
        },
        "additionalneeds": "Breakfast"
    }

    response = request_context.post(f"{base_url}/booking", data=request_body)

    # Validations
    assert response.ok
    assert response.status == 200

    # field validations
    response_body = response.json()
    print("response_body", response_body)

    assert "bookingid" in response_body
    assert "booking" in response_body

    # data validation
    booking_data = response_body["booking"]

    assert booking_data["firstname"] == 'Jim'
    assert booking_data["lastname"] == 'Brown'
    assert booking_data["totalprice"] == 1000
    assert booking_data["depositpaid"] == True
    assert booking_data["additionalneeds"] == 'Breakfast'

    # nested json validation
    bookingdates_data = booking_data["bookingdates"]
    assert bookingdates_data["checkin"] == '2025-07-01'
    assert bookingdates_data["checkout"] == '2025-07-05'

    # Close the API context
    request_context.dispose()

