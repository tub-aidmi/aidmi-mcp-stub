import json
import sys

_SALESFORCE_CONTACT = {
    "object": "Salesforce_Contact",
    "fields": [
        {"name": "Id", "type": "id"},
        {"name": "FirstName", "type": "string"},
        {"name": "LastName", "type": "string"},
        {"name": "Email", "type": "email"},
        {"name": "AccountId", "type": "reference"},
    ],
}


def get_mock_metadata(system_object: str) -> str:
    if system_object == "Salesforce_Contact":
        return json.dumps(_SALESFORCE_CONTACT, indent=2)
    return json.dumps(
        {
            "error": "schema not found",
            "system_object": system_object,
            "fields": [],
        }
    )


def validate_mock_mapping(mapping_json: str) -> str:
    try:
        parsed = json.loads(mapping_json)
        print(json.dumps(parsed), file=sys.stderr)
        return "SUCCESS: Mapping received and syntax validation passed."
    except json.JSONDecodeError:
        return "ERROR: Invalid JSON format."
