"""
AWS Configuration for Sentiment Pipeline
"""
import os
from dotenv import load_dotenv

load_dotenv()

# AWS Credentials (use IAM role on EC2 in production)
AWS_ACCESS_KEY = os.getenv('AWS_ACCESS_KEY_ID', '')
AWS_SECRET_KEY = os.getenv('AWS_SECRET_ACCESS_KEY', '')
AWS_REGION = os.getenv('AWS_REGION', 'us-east-1')

# Kinesis Configuration
KINESIS_STREAM_NAME = 'reddit-sentiment-stream'
KINESIS_PARTITION_KEY = 'subreddit'

# S3 Configuration
S3_BUCKET_NAME = os.getenv('S3_BUCKET_NAME', 'sentiment-pipeline-raw-data')
S3_RAW_PREFIX = 'raw'
S3_PROCESSED_PREFIX = 'processed'

# RDS PostgreSQL Configuration
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_NAME = os.getenv('DB_NAME', 'sentiment_pipeline')
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')

# Database connection string
DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# SNS Configuration for alerts
SNS_TOPIC_ARN = os.getenv('SNS_TOPIC_ARN', '')
ALERT_EMAIL = os.getenv('ALERT_EMAIL', 'your.email@example.com')

# CloudWatch Configuration
CLOUDWATCH_NAMESPACE = 'SentimentPipeline'
CLOUDWATCH_LOG_GROUP = '/aws/sentiment-pipeline'

def get_aws_session():
    """Create boto3 session with credentials"""
    import boto3
    
    if AWS_ACCESS_KEY and AWS_SECRET_KEY:
        session = boto3.Session(
            aws_access_key_id=AWS_ACCESS_KEY,
            aws_secret_access_key=AWS_SECRET_KEY,
            region_name=AWS_REGION
        )
    else:
        # Use IAM role credentials (recommended for EC2)
        session = boto3.Session(region_name=AWS_REGION)
    
    return session

def get_kinesis_client():
    """Get Kinesis client"""
    session = get_aws_session()
    return session.client('kinesis')

def get_s3_client():
    """Get S3 client"""
    session = get_aws_session()
    return session.client('s3')

def get_sns_client():
    """Get SNS client"""
    session = get_aws_session()
    return session.client('sns')

def get_cloudwatch_client():
    """Get CloudWatch client"""
    session = get_aws_session()
    return session.client('cloudwatch')

# Testing configuration
if __name__ == "__main__":
    print("Testing AWS configuration...")
    print(f"Region: {AWS_REGION}")
    print(f"Kinesis Stream: {KINESIS_STREAM_NAME}")
    print(f"S3 Bucket: {S3_BUCKET_NAME}")
    print(f"Database: {DB_NAME}")
    
    # Test connections (will fail until we set up AWS - that's OK!)
    try:
        kinesis = get_kinesis_client()
        response = kinesis.describe_stream(StreamName=KINESIS_STREAM_NAME)
        print(f"✓ Kinesis connection successful")
        print(f"  Stream Status: {response['StreamDescription']['StreamStatus']}")
    except Exception as e:
        print(f"✗ Kinesis connection failed (expected until AWS is set up): {e}")