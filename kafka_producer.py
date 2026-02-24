from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

levels = ["INFO", "WARNING", "ERROR"]
services = ["auth", "payment", "orders"]

while True:
    log = {
        "timestamp": time.time(),
        "level": random.choice(levels),
        "service": random.choice(services),
        "response_time": random.randint(50, 500)
    }
    
    producer.send("logs-topic", log)
    print("Sent:", log)
    time.sleep(1)
