# Serverless Feedback Management System

A serverless application built using AWS services to collect, validate, and store user feedback securely and efficiently.

## Architecture

The application follows a serverless architecture:

**User → API Gateway → AWS Lambda → Amazon DynamoDB**

1. Users submit feedback through an HTTP POST request.
2. API Gateway receives the request.
3. AWS Lambda validates and processes the feedback.
4. Valid feedback is stored in DynamoDB.
5. The API returns an appropriate response.

See [`architecture/architecture.md`](architecture/architecture.md) for architecture details.

## Technology Stack

- **Language:** Python 3.11
- **Cloud Provider:** Amazon Web Services (AWS)
- **API:** Amazon API Gateway (HTTP API)
- **Compute:** AWS Lambda
- **Database:** Amazon DynamoDB
- **Infrastructure as Code:** AWS SAM
- **Testing:** Pytest
- **SDK:** Boto3

## Project Structure

```text
serverless-feedback-management/
├── architecture/
│   └── architecture.md
├── src/
│   ├── __init__.py
│   ├── lambda_function.py
│   └── requirements.txt
├── tests/
│   └── test_lambda_function.py
├── .gitignore
├── README.md
├── requirements.txt
└── template.yaml
```

## Features

- Serverless feedback submission API
- Input validation
- Unique feedback ID generation
- UTC timestamp for each feedback record
- DynamoDB integration
- Structured JSON responses
- Error handling and logging
- Least-privilege database access
- Unit testing with mocked DynamoDB
- SAM-based infrastructure definition

## API Endpoint

| Method | Path | Purpose |
|---|---|---|
| POST | `/feedback` | Submit feedback |

### Sample Request

```json
{
  "name": "Deepa",
  "email": "deepa@example.com",
  "message": "Great application!"
}
```

### Sample Success Response

```json
{
  "message": "Feedback submitted successfully",
  "feedback_id": "generated-uuid"
}
```

## Configuration

- **Runtime:** Python 3.11
- **AWS Region:** `ap-southeast-2`
- **Lambda Memory:** 128 MB
- **Lambda Timeout:** 5 seconds
- **DynamoDB Billing:** On-demand (`PAY_PER_REQUEST`)

## Local Setup and Testing

Create and activate a Python virtual environment:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
pip install pytest
```

Run unit tests:

```powershell
python -m pytest tests/ -v
```

Validate the SAM template:

```powershell
sam validate --lint --region ap-southeast-2
```

Build the application:

```powershell
sam build
```

Docker is not required for the successful local build performed using the above command.

## Performance Considerations

The DynamoDB resource is initialized outside the Lambda handler to allow reuse across warm invocations. Lightweight dependencies and a short initialization path help reduce overhead. These measures do not eliminate Lambda cold starts.

## Security

- IAM permissions follow the principle of least privilege.
- Lambda is granted `dynamodb:PutItem` access only to the designated DynamoDB table.
- Input validation is performed before database operations.
- Credentials and environment-specific secrets are not committed to the repository.

## Deployment Status

**Current status:** Successfully deployed to AWS in the Asia Pacific (Sydney) region. All five unit tests pass, SAM validation and build completed successfully, and a live API-to-DynamoDB integration test passed.

- **API endpoint:** `https://w1yage1l3d.execute-api.ap-southeast-2.amazonaws.com/feedback`
- **Method:** `POST`
- **DynamoDB table:** `serverless-feedback-management-FeedbackTable-1MOHGFKBP8NPN`
- **Stack:** `serverless-feedback-management`
- **Region:** `ap-southeast-2`
- **Authentication:** The API currently has no authentication. Do not use it to submit sensitive information.

## Author

Developed as part of the UpStart Interns AWS Serverless Application Design task.