# Kafka Real-Time Log Analytics Project

## Requirements
- Kafka running on localhost:9092
- Python 3.9+

## Setup Instructions

1. Install dependencies:
   pip install -r requirements.txt

2. Start Kafka & Zookeeper and create topic:
   kafka-topics.sh --create --topic logs-topic --bootstrap-server localhost:9092

3. Run Producer:
   python kafka_producer.py

4. In another terminal, run Dashboard:
   streamlit run dashboard.py

5. In another terminal, run Kafka Consumer (DB):
   python kafka_consumer_db.py

6. In another terminal, run FastAPI:
   python -m uvicorn app:app --host 0.0.0.0 --port 8000

## Docker Installation & Deployment

### Prerequisites
- Docker 20.10+
- Docker Compose 1.29+

### Quick Start with Docker Compose

1. Install Docker:
   - **Windows**: Download from https://www.docker.com/products/docker-desktop
   - **Mac**: `brew install docker docker-compose`
   - **Linux**: `sudo apt-get install docker.io docker-compose`

2. Verify installation:
   ```bash
   docker --version
   docker-compose --version
   ```

3. Create `docker-compose.yml` in project root:
   ```yaml
   version: '3.8'
   
   services:
     zookeeper:
       image: confluentinc/cp-zookeeper:7.5.0
       environment:
         ZOOKEEPER_CLIENT_PORT: 2181
       ports:
         - "2181:2181"
   
     kafka:
       image: confluentinc/cp-kafka:7.5.0
       depends_on:
         - zookeeper
       ports:
         - "9092:9092"
       environment:
         KAFKA_BROKER_ID: 1
         KAFKA_ZOOKEEPER_CONNECT: zookeeper:2181
         KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://kafka:29092,PLAINTEXT_HOST://localhost:9092
         KAFKA_LISTENER_SECURITY_PROTOCOL_MAP: PLAINTEXT:PLAINTEXT,PLAINTEXT_HOST:PLAINTEXT
         KAFKA_INTER_BROKER_LISTENER_NAME: PLAINTEXT
         KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
   
     app:
       build: .
       ports:
         - "8000:8000"
         - "8501:8501"
       depends_on:
         - kafka
       environment:
         KAFKA_BOOTSTRAP_SERVERS: kafka:29092
   ```

4. Create `Dockerfile` in project root:
   ```dockerfile
   FROM python:3.11-slim
   
   WORKDIR /app
   
   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt
   
   COPY . .
   
   CMD ["sh", "-c", "python kafka_producer.py & python kafka_consumer_db.py & python -m uvicorn app:app --host 0.0.0.0 --port 8000"]
   ```

5. Start all services:
   ```bash
   docker-compose up -d
   ```

6. Access services:
   - FastAPI: http://localhost:8000
   - Logs: http://localhost:8000/logs
   - Kafka: localhost:9092

7. Stop services:
   ```bash
   docker-compose down
   ```

### Individual Docker Commands

Run Kafka only:
```bash
docker run -d -p 9092:9092 confluentinc/cp-kafka:7.5.0
```

Build and run app:
```bash
docker build -t kafka-analytics .
docker run -p 8000:8000 kafka-analytics
```

This project demonstrates real-time log streaming using Kafka and visualization using Streamlit, with optional containerized deployment.
