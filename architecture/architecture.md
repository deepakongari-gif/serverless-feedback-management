
# Serverless Feedback Management System – Architecture

## 1. Overview
The Serverless Feedback Management System is a cloud-based application designed to collect and store user feedback using AWS serverless services.

## 2. Architecture Flow

1. The user submits feedback through an HTTP POST request.
2. Amazon API Gateway receives the request at the `/feedback` endpoint.
3. API Gateway invokes the AWS Lambda function.
4. The Lambda function validates the submitted data.
5. Valid feedback is stored in Amazon DynamoDB.
6. The API returns a success or error response to the user.

## 3. AWS Services Used

- **Amazon API Gateway:** Provides the HTTP API endpoint.
- **AWS Lambda:** Executes the Python feedback-processing logic.
- **Amazon DynamoDB:** Stores feedback records.
- **AWS SAM:** Defines and packages the serverless infrastructure.
- **AWS IAM:** Controls Lambda's access to DynamoDB.

## 4. Security

- Lambda uses a least-privilege IAM policy.
- DynamoDB access is restricted to the feedback table.
- Input validation is performed before storing records.
- AWS credentials are not stored in source code.

## 5. Performance and Cold Starts

- The DynamoDB resource is initialized outside the Lambda handler so it can be reused across warm invocations.
- The function uses a lightweight dependency set.
- Lambda memory is configured to 128 MB and timeout to 5 seconds.
- These optimizations can reduce initialization overhead but do not eliminate cold starts.

## 6. Deployment Configuration

- Runtime: Python 3.11
- Region: Asia Pacific (Mumbai) – ap-south-1
- Database: DynamoDB on-demand billing
- API: API Gateway HTTP API
- Infrastructure: AWS SAM

## 7. Current Status

The Lambda function and unit tests have been implemented. SAM build and template validation have passed. Cloud deployment is pending.