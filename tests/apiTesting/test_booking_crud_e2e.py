from datetime import datetime, timedelta
import json
from time import strptime
from playwright.sync_api import Playwright
import pytest


base_url = "https://restful-booker.herokuapp.com"

@pytest.fixture(scope="session")
def request_context(playwright:Playwright):
    request_context = playwright.request.new_context()
    return request_context

def read_json(file_path):
    file = open(file_path, "r")
    return json.load(file)


# 1)Create Booking
def test_create_booking(request_context):
    request_body = read_json("tests/testData/post_request_body.json")

    response = request_context.post(f"{base_url}/booking", data=request_body)

    assert response.ok, "POST request failed"
    assert response.status == 200
    response_body = response.json()
    print("create booking response", response_body)

    assert "bookingid" in response_body

    booking_response = response_body["booking"]

    # validate booking response
    assert booking_response["firstname"] == request_body["firstname"]
    assert booking_response["lastname"] == request_body["lastname"]
    assert booking_response["totalprice"] == request_body["totalprice"]
    assert booking_response["depositpaid"] == request_body["depositpaid"]
    assert booking_response["additionalneeds"] == request_body["additionalneeds"]
    assert booking_response["bookingdates"]["checkin"] == request_body["bookingdates"]["checkin"]
    assert booking_response["bookingdates"]["checkout"] == request_body["bookingdates"]["checkout"]

    # get bookingid and make it globally accessible
    global bookingId, checkin_date, checkout_date
    bookingId = response_body["bookingid"]
    checkin_date = booking_response["bookingdates"]["checkin"]
    checkout_date = booking_response["bookingdates"]["checkout"]


# get booking using id
def test_get_booking_by_id(request_context):
    response = request_context.get(f"{base_url}/booking/{bookingId}")

    assert response.ok
    assert response.status == 200
    
    response_body = response.json()
    print("get booking by id response", response_body)

    assert "firstname" in response_body
    assert "lastname" in response_body

# get booking using name
def test_get_booking_using_name(request_context):
    names_params = {"firstname":"Jim", "lastname":"Brown"}
    response = request_context.get(f"{base_url}/booking", params=names_params)

    assert response.ok
    assert response.status == 200

    response_body = response.json()
    print("get booking by names response", response_body)

    assert len(response_body) > 0


# get booking using dates
def test_get_booking_using_dates(request_context):
    checkin_filter = datetime.strptime(checkin_date, '%Y-%m-%d') - timedelta(days=1)
    date_params = {"checkin":str(checkin_filter), "checkout":str(checkout_date)}
    response = request_context.get(f"{base_url}/booking", params=date_params)

    assert response.ok
    assert response.status == 200
    response_body = response.json()
    print("get booking by dates response", response_body)

    assert len(response_body) > 0  


# create token
def test_create_token(request_context):
    request_body = read_json("tests/testData/token_request_body.json")
    response = request_context.post(f"{base_url}/auth", data=request_body)
    
    assert response.ok
    assert response.status == 200

    response_body = response.json()
    print("create token response", response_body)

    assert "token" in response_body

    # save token value
    global token
    token = response_body["token"]


# Partial update booking
def test_update_partial_booking(request_context):
    request_body = read_json("tests/testData/patch_request_body.json")

    response = request_context.patch(f"{base_url}/booking/{bookingId}", 
                                     data=request_body,
                                     headers = {"Cookie":f"token={token}"})

    assert response.ok
    assert response.status == 200
    response_body = response.json()
    print("update partial booking response", response_body)


    for key in request_body.keys():
        assert key in response_body
        assert response_body[key] == request_body[key]


# Update booking
def test_update_booking(request_context):
    request_body =read_json('tests/testData/put_request_body.json')
    response = request_context.put(f"{base_url}/booking/{bookingId}", 
                         data=request_body,
                         headers={"Cookie":f"token={token}"})
    
    assert response.ok
    assert response.status == 200

    response_body = response.json()
    print("update booking response", response_body)

    for key in request_body.keys():
        assert key in response_body
        assert response_body[key] == request_body[key]


# Delete Booking
def test_delete_booking(request_context):
    response = request_context.delete(f"{base_url}/booking/{bookingId}",
                                      headers={"Cookie":f"token={token}"})
    
    assert response.ok
    assert response.status == 201

    print("booking is deleted")



         

