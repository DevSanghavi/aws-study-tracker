import json
import os
import re
import uuid

TABLE = os.environ.get("TABLE_NAME", "study-tasks")
table = None
ID = re.compile(r"^[A-Za-z0-9-]{8,64}$")


def reply(code, data):
    return {"statusCode": code, "headers": {"Content-Type": "application/json"}, "body": json.dumps(data)}


def lambda_handler(event, context):
    global table
    if table is None:
        import boto3
        table = boto3.resource("dynamodb").Table(TABLE)
    method = event.get("requestContext", {}).get("http", {}).get("method", "GET")
    query = event.get("queryStringParameters") or {}
    try:
        body = json.loads(event.get("body") or "{}")
        owner = str(body.get("owner") or query.get("owner") or "")
        if not ID.match(owner):
            return reply(400, {"error": "invalid owner"})
        if method == "GET":
            r = table.query(KeyConditionExpression="#o = :o", ExpressionAttributeNames={"#o": "owner"},
                            ExpressionAttributeValues={":o": owner})
            return reply(200, r["Items"])
        if method == "POST":
            text = str(body.get("text") or "").strip()[:200]
            if not text:
                return reply(400, {"error": "text is required"})
            item = {"owner": owner, "id": str(uuid.uuid4()), "text": text}
            table.put_item(Item=item)
            print("task added", item["id"])
            return reply(201, item)
        if method == "DELETE":
            table.delete_item(Key={"owner": owner, "id": str(query.get("id", ""))})
            return reply(200, {"deleted": True})
        return reply(405, {"error": "method not allowed"})
    except (ValueError, AttributeError):
        return reply(400, {"error": "bad request"})
