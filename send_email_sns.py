import boto3

# Create SNS client
sns = boto3.client('sns', region_name='ap-south-1')  # use your region (e.g. ap-south-1 for Mumbai)

# Your existing SNS topic ARN (replace this)
topic_arn = "arn:aws:sns:ap-south-1:123456789012:ClientAlertTopic"

# Message to send
message = "🚀 Container Security Scan Completed!\n\nAll containers have passed compliance checks. Detailed report is available in S3 bucket."
subject = "Container Security Alert - AWS SNS Demo"

# Publish the message
response = sns.publish(
    TopicArn=topic_arn,
    Message=message,
    Subject=subject
)

print("✅ Email notification sent successfully!")
print("Message ID:", response['MessageId'])
