from azure.eventhub import EventHubProducerClient
import os
from dotenv import load_dotenv

load_dotenv()

def get_producer():
    connection_str = os.getenv("EVENT_HUB_CONNECTION_STRING")
    eventhub_name = os.getenv("EVENT_HUB_NAME")

    return EventHubProducerClient.from_connection_string(
        conn_str=connection_str,
        eventhub_name=eventhub_name
    )