from kafka import KafkaConsumer
import json
from db import SessionLocal, init_db
from models import Log


def main():
    # ensure database tables exist before consuming
    init_db()
    consumer = KafkaConsumer(
        'logs-topic',
        bootstrap_servers='localhost:9092',
        value_deserializer=lambda m: json.loads(m.decode('utf-8')),
        auto_offset_reset='latest',
        enable_auto_commit=True,
    )

    db = SessionLocal()
    try:
        for message in consumer:
            data = message.value
            log = Log(
                timestamp=data.get('timestamp'),
                level=data.get('level'),
                service=data.get('service'),
                response_time=data.get('response_time'),
            )
            db.add(log)
            db.commit()
    finally:
        db.close()


if __name__ == '__main__':
    main()
