import time
from connection.eventhub_connection import get_producer
from generator.transaction_generator import generate_transaction
from api.producer_api import send_events

def main():
    producer = get_producer()

    while True:
        events = [generate_transaction() for _ in range(5)]

        send_events(producer, events)

        for e in events:
            print("Sent:", e)

        time.sleep(1)

if __name__ == "__main__":
    main()