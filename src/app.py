import json
import os

import boto3
from botocore.exceptions import ClientError

table = boto3.resource("dynamodb").Table(os.environ["RESUME_TABLE"])
ALLOWED_SECTIONS = {"personal", "experience", "education", "skills"}


def _response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body, default=str),
    }


def lambda_handler(event, context):
    section = (event.get("pathParameters") or {}).get("section")
    if section not in ALLOWED_SECTIONS:
        return _response(404, {"message": "Resume section not found"})

    try:
        result = table.get_item(Key={"PK": "RESUME", "SK": section.upper()})
        item = result.get("Item")
        if not item:
            return _response(404, {"message": "Resume data not found"})
        return _response(200, {"section": section, "data": item["data"]})
    except ClientError:
        return _response(500, {"message": "Unable to retrieve resume data"})
