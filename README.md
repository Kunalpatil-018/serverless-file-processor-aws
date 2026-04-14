# 🚀 Serverless File Processing System on AWS

## 📌 Overview

This project demonstrates a **serverless, event-driven file processing system** built using AWS services. Files uploaded to Amazon S3 automatically trigger an AWS Lambda function, which processes and organizes them without any manual intervention.

DevOps principles such as automation, scalability, and monitoring.

---

## 🏗️ Architecture

User uploads file → Amazon S3 → AWS Lambda → Amazon CloudWatch

* S3 triggers Lambda on file upload
* Lambda processes file and moves it to appropriate folder
* CloudWatch logs execution details

---

## ⚙️ Tech Stack

* AWS Lambda
* Amazon S3
* Amazon CloudWatch
* AWS IAM
* Python (Boto3 SDK)

---

## 🔄 Workflow

1. User uploads file to S3 bucket (`uploads/`)
2. S3 triggers Lambda function automatically
3. Lambda reads file content
4. Validates file type
5. Moves valid files to `processed/` folder
6. Moves invalid files to `rejected/` folder
7. Logs execution details in CloudWatch

---

## 🚀 Features

* Event-driven architecture
* Automatic file processing
* File validation system
* Organized storage (processed/rejected folders)
* Fully serverless (no server management)
* Scalable and cost-efficient

---

## 📸 Demo

Screenshots available in `/screenshots` folder:

* CloudWatch logs showing execution
* S3 upload and folder structure
* Lambda execution

---

## 🔐 Security

* IAM role with least privilege access
* Secure interaction between Lambda and S3
* No hardcoded credentials

---

## 💡 Key Learnings

* Serverless architecture design
* Event-driven workflows in AWS
* IAM role and permission management
* Debugging with CloudWatch logs
* File automation using Lambda

---

## 📈 Future Improvements

* API Gateway integration for file upload
* CI/CD pipeline using GitHub Actions
* File metadata storage (DynamoDB)
* Notification system (SNS/Email alerts)

---

## 👨‍💻 Author

**Kunal G Patil**
