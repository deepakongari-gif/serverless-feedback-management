import json
import os
import uuid
import logging
from datetime import datetime, timezone

import boto3

# Configure logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Initialize DynamoDB outside the handler
dynamodb = boto3.resource(
    "dynamodb",
    region_name=os.environ.get("AWS_REGION", "ap-southeast-2")
)

TABLE_NAME = os.environ.get("TABLE_NAME", "FeedbackTable")
table = dynamodb.Table(TABLE_NAME)


def response(status_code, body):
    """Return a standard API Gateway response."""
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(body)
    }


def lambda_handler(event, context):
    """Process feedback submitted through API Gateway."""

    try:
        body = event.get("body")

        if isinstance(body, str):
            body = json.loads(body)

        if not isinstance(body, dict):
            return response(400, {
                "error": "Request body must be a valid JSON object"
            })

        name = body.get("name")
        email = body.get("email")
        message = body.get("message")

        if not all(
            isinstance(value, str) and value.strip()
            for value in [name, email, message]
        ):
            return response(400, {
                "error": "Name, email and message are required"
            })

        name = name.strip()
        email = email.strip()
        message = message.strip()

        if "@" not in email:
            return response(400, {
                "error": "Please provide a valid email address"
            })

        feedback_id = str(uuid.uuid4())

        feedback = {
            "feedback_id": feedback_id,
            "name": name,
            "email": email,
            "message": message,
            "created_at": datetime.now(timezone.utc).isoformat()
        }

        table.put_item(Item=feedback)

        logger.info("Feedback successfully stored: %s", feedback_id)

        return response(201, {
            "message": "Feedback submitted successfully",
            "feedback_id": feedback_id
        })

    except json.JSONDecodeError:
        return response(400, {
            "error": "Invalid JSON format"
        })

    except Exception:
        logger.exception("Error processing feedback")
        return response(500, {
            "error": "Internal server error"
        })
