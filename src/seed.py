import json
import os
import urllib.request

import boto3

table = boto3.resource("dynamodb").Table(os.environ["RESUME_TABLE"])


def send_response(event, context, status, reason=None):
    payload = {
        "Status": status,
        "Reason": reason or f"See CloudWatch log stream: {context.log_stream_name}",
        "PhysicalResourceId": event.get("PhysicalResourceId", context.log_stream_name),
        "StackId": event["StackId"],
        "RequestId": event["RequestId"],
        "LogicalResourceId": event["LogicalResourceId"],
        "Data": {"Message": "Resume data seed operation completed"},
    }
    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        event["ResponseURL"], data=body,
        headers={"content-type": "", "content-length": str(len(body))},
        method="PUT",
    )
    with urllib.request.urlopen(request, timeout=10):
        pass


def lambda_handler(event, context):
    try:
        if event["RequestType"] in ("Create", "Update"):
            path = os.path.join(os.path.dirname(__file__), "resume.json")
            with open(path, encoding="utf-8") as file:
                resume = json.load(file)
            with table.batch_writer() as batch:
                for section, data in resume.items():
                    batch.put_item(Item={
                        "PK": "RESUME", "SK": section.upper(), "data": data
                    })
        send_response(event, context, "SUCCESS")
    except Exception as exc:
        send_response(event, context, "FAILED", str(exc))
