from azure.eventhub import EventData
import json

def send_events(producer, events):
    batch = producer.create_batch()

    for event in events:
        try:
            batch.add(EventData(json.dumps(event)))
        except ValueError:
            producer.send_batch(batch)
            batch = producer.create_batch()
            batch.add(EventData(json.dumps(event)))

    producer.send_batch(batch)