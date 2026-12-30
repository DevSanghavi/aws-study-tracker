# AWS Study Task Tracker
Serverless app: S3 -> API Gateway -> Lambda -> DynamoDB, with IAM and CloudWatch.

## Features
Add, list and delete study tasks.

## Setup
1. DynamoDB table `study-tasks` (keys `owner`, `id`).
2. Lambda `study-api` from `lambda/`, with query/put/delete access to the table.
3. HTTP API routes GET, POST, DELETE `/tasks`, with CORS.
4. Put the API address in `site/config.js` and upload `site/` to S3.

## Security note
The browser id is not a login. Do not store private data.

## Demo video
ADD_LINK
