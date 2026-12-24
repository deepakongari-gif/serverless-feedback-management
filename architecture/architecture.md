# Serverless Feedback Management System – Architecture

## 1. Overview

The Serverless Feedback Management System is a cloud-based application designed to collect, validate, and store user feedback using AWS serverless services.

## 2. Architecture Flow

**User → Amazon API Gateway → AWS Lambda → Amazon DynamoDB**

1. The user submits feedback through an HTTP POST request.
2. Amazon API Gateway receives the request at the `/feedback` endpoint.
3. API Gateway invokes the AWS Lambda function.
4. The Lambda function validates the submitted data, including the required name, email, and message fields.
5. Valid feedback is assigned a unique feedback ID and UTC timestamp.
6. The feedback record is stored in Amazon DynamoDB.
7. The API returns an appropriate JSON success or error response to the user.

## 3. AWS Services Used

- **Amazon API Gateway:** Provides the HTTP API endpoint (`POST /feedback`).
- **AWS Lambda:** Executes the Python feedback-processing logic.
- **Amazon DynamoDB:** Stores feedback records.
- **AWS SAM:** Defines, validates, and packages the serverless infrastructure.
- **AWS IAM:** Controls Lambda's access to DynamoDB.

## 4. Security

- Lambda uses a least-privilege IAM policy.
- DynamoDB access is restricted to the designated feedback table.
- The Lambda execution role permits only the required `dynamodb:PutItem` action.
- Input validation is performed before database operations.
- AWS credentials are not stored in source code.

## 5. Performance and Cold Starts

- The DynamoDB resource is initialized outside the Lambda handler so it can be reused across warm invocations.
- The function uses a lightweight dependency set.
- Lambda memory is configured to 128 MB and timeout to 5 seconds.
- These optimizations can reduce initialization overhead but do not eliminate cold starts.

## 6. Deployment Configuration

- **Runtime:** Python 3.11
- **Database:** DynamoDB on-demand billing (`PAY_PER_REQUEST`)
- **API:** API Gateway HTTP API
- **Infrastructure:** AWS SAM
- **Lambda Memory:** 128 MB
- **Lambda Timeout:** 5 seconds

## 7. Deployment Details

- **Deployment status:** Successfully deployed to AWS.
- **CloudFormation stack:** `serverless-feedback-management`
- **Region:** `ap-southeast-2` (Asia Pacific - Sydney)
- **API endpoint:** `https://w1yage1l3d.execute-api.ap-southeast-2.amazonaws.com/feedback`
- **HTTP method:** `POST`
- **DynamoDB table:** `serverless-feedback-management-FeedbackTable-1MOHGFKBP8NPN`
- **Integration test:** Successful feedback submission through API Gateway and verification of the stored record in DynamoDB.
- **Unit tests:** All five tests passed.
- **Authentication:** The API currently has no authentication; it is a public endpoint.
