# Real-Time Social Media Sentiment Pipeline

A production-grade real-time data pipeline that processes Reddit posts from financial subreddits, performs sentiment analysis using Apache Spark Structured Streaming, and stores results in AWS.

## Architecture
```
Reddit API → Python Producer → AWS Kinesis → Spark Streaming → PostgreSQL/S3
                                                    ↓
                                            Airflow Orchestration
                                                    ↓
                                            Streamlit Dashboard
```

## Tech Stack

- **Data Collection**: Python, PRAW (Reddit API)
- **Message Queue**: AWS Kinesis Data Streams
- **Stream Processing**: Apache Spark Structured Streaming
- **Storage**: AWS S3 (raw data), AWS RDS PostgreSQL (processed data)
- **Orchestration**: Apache Airflow
- **Sentiment Analysis**: VADER
- **Visualization**: Streamlit

## Current Status

**Work in Progress** - Building step-by-step

- [x] Project structure created
- [x] Git repository initialized
- [ ] Configuration files
- [ ] Reddit producer
- [ ] Spark streaming job
- [ ] Airflow DAGs
- [ ] Dashboard

## What This Demonstrates

- Real-time stream processing
- Cloud-native architecture (AWS)
- Data quality monitoring
- Production-grade error handling
- Workflow orchestration

## Author

Mohammad Mahmud
- LinkedIn: [linkedin.com/in/mahmud45](https://linkedin.com/in/mahmud45)
- GitHub: [github.com/mahmud45](https://github.com/mahmud45)

---

*Built as part of my data engineering portfolio*
