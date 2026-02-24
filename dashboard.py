import streamlit as st
import pandas as pd
from kafka import KafkaConsumer
import json

st.title("Kafka Real-Time Log Dashboard")

consumer = KafkaConsumer(
    'logs-topic',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    auto_offset_reset='latest',
    enable_auto_commit=True
)

logs = []

for message in consumer:
    logs.append(message.value)
    df = pd.DataFrame(logs)

    total_logs = len(df)
    error_logs = len(df[df["level"] == "ERROR"])
    error_rate = (error_logs / total_logs) * 100 if total_logs > 0 else 0

    st.metric("Total Logs", total_logs)
    st.metric("Error Rate (%)", round(error_rate, 2))

    st.bar_chart(df["level"].value_counts())
    st.line_chart(df["response_time"])
