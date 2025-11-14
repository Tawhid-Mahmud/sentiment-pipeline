# Real-Time Social Media Sentiment Pipeline

A production-grade real-time data pipeline that processes Reddit posts from financial subreddits, performs sentiment analysis using Apache Spark Structured Streaming, and stores results in AWS.

## ÔøΩÔøΩÔ∏è Architecture
```
Reddit API ‚Üí Python Producer ‚Üí AWS Kinesis ‚Üí Spark Streaming ‚Üí PostgreSQL/S3
                                                    ‚Üì
                                            Airflow Orchestration
                                                    ‚Üì
                                            Streamlit Dashboard
```

## Ìª†Ô∏è Tech Stack

- **Data Collection**: Python, PRAW (Reddit API)
- **Message Queue**: AWS Kinesis Data Streams
- **Stream Processing**: Apache Spark Structured Streaming
- **Storage**: AWS S3 (raw data), AWS RDS PostgreSQL (processed data)
- **Orchestration**: Apache Airflow
- **Sentiment Analysis**: VADER
- **Visualization**: Streamlit

## Ì∫Ä Current Status

Ì¥® **Work in Progress** - Building step-by-step

- [x] Project structure created
- [x] Git repository initialized
- [ ] Configuration files
- [ ] Reddit producer
- [ ] Spark streaming job
- [ ] Airflow DAGs
- [ ] Dashboard

## Ì≥ä What This Demonstrates

- Real-time stream processing
- Cloud-native architecture (AWS)
- Data quality monitoring
- Production-grade error handling
- Workflow orchestration

## Ì±§ Author

Mohammad Mahmud
- LinkedIn: [linkedin.com/in/mahmud45](https://linkedin.com/in/mahmud45)
- GitHub: [github.com/mahmud45](https://github.com/mahmud45)

---

*Built as part of my data engineering portfolio*
