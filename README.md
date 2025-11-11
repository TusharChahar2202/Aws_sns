# AWS SNS Email Notification Demo 🚀

This mini-project demonstrates **hands-on AWS experience** by automating email alerts using **Amazon Simple Notification Service (SNS)**.

### 🔧 Tech Used
- AWS SNS (Topic + Subscription)
- AWS SES (for verified email delivery)
- IAM Roles/Policies
- Python (boto3 SDK)
- CloudWatch (delivery monitoring)

### 📩 Use Case
Used in **Container Security & CSPM Dashboard** to notify clients automatically whenever a container scan completes or detects new vulnerabilities.

### 🧠 Steps
1. Create an SNS Topic (`ClientAlertTopic`).
2. Subscribe client emails.
3. Verify addresses through AWS SES.
4. Run `send_email_sns.py` to trigger notification.

### 📎 Example Message
