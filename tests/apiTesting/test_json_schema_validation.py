from jsonschema import validate, ValidationError
from playwright.sync_api import Playwright


def validate_json_schema(response_body, schema):
    try:
        validate(instance=response_body, schema=schema)
        print("Schema validation successfull")
        return True
    except ValidationError as e:
        print("Schema validation failed")
        return False



def test_validate_json_schema_validation(playwright:Playwright):
    request_context = playwright.request.new_context()
    response = request_context.get("https://mocktarget.apigee.net/json")

    response_body = response.json()
    print("response_body", response_body)

    schema = {
        "type": "object",
        "properties": {
            "firstName": {
                "type": "string"
            },
            "lastName": {
                "type": "string"
            },
            "city": {
                "type": "string"
            },
            "state": {
                "type": "string"
            }
        },
        "required": [
            "firstName",
            "lastName",
            "city",
            "state"
        ]
    }
    

    is_valid = validate_json_schema(response_body, schema)
    assert is_valid

    request_context.dispose()
