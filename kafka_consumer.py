from kafka import KafkaConsumer
import json
import pandas as pd

consumer = KafkaConsumer(
    'logs-topic',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

for message in consumer:
    log = message.value
    df = pd.DataFrame([log])
    
    df["is_error"] = df["level"] == "ERROR"
    print(df)
