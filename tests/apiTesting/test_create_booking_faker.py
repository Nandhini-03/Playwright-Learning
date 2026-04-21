from datetime import datetime, timedelta

from playwright.sync_api import Playwright
from faker import Faker 

def test_create_booking(playwright:Playwright):
    base_url = "https://restful-booker.herokuapp.com"

    # create request context
    request_context = playwright.request.new_context()

    faker = Faker()
    
    first_name = faker.first_name()
    last_name = faker.last_name()
    total_price = faker.random_int(min=500, max = 5000)
    deposit_paid = faker.boolean()
    check_in = datetime.now().strftime("%Y-%m-%d")
    check_out = (datetime.now() + timedelta(days=5)).strftime("%Y-%m-%d")
    additional_need = faker.word()


    request_body = {
        "firstname": first_name,
        "lastname": last_name,
        "totalprice": total_price,
        "depositpaid": deposit_paid,
        "bookingdates": {
            "checkin": check_in,
            "checkout": check_out
        },
        "additionalneeds": additional_need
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

    assert booking_data["firstname"] == first_name
    assert booking_data["lastname"] == last_name
    assert booking_data["totalprice"] == total_price
    assert booking_data["depositpaid"] == deposit_paid
    assert booking_data["additionalneeds"] == additional_need

    # nested json validation
    bookingdates_data = booking_data["bookingdates"]
    assert bookingdates_data["checkin"] == check_in
    assert bookingdates_data["checkout"] == check_out

    # Close the API context
    request_context.dispose()

