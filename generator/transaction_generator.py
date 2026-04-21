import random
import uuid
from datetime import datetime

VALID_USERS = [f"u{101+i}" for i in range(10)]
UNKNOWN_USERS = [f"u{200+i}" for i in range(10)]

ACCOUNTS = [f"a{501+i}" for i in range(10)]
DEVICES = [f"d{201+i}" for i in range(10)]
MERCHANTS = [f"m{301+i}" for i in range(10)]

LOCATIONS = ["Delhi","Mumbai","Hyderabad","Chennai","Bangalore"]
PAYMENT_METHODS = ["UPI","card","wallet","crypto"]

def generate_transaction():

    if random.random() < 0.85:
        idx = random.randint(0, 9)
        user_id = VALID_USERS[idx]
        account_id = ACCOUNTS[idx]
        device_id = DEVICES[idx]
    else:
        user_id = random.choice(UNKNOWN_USERS)
        account_id = f"a{random.randint(800,900)}"
        device_id = f"d{random.randint(400,500)}"

    amount = random.choice([
        random.randint(100, 2000),
        random.randint(15000, 30000)
    ])

    return {
        "transaction_id": str(uuid.uuid4()),
        "user_id": user_id,
        "account_id": account_id,
        "merchant_id": random.choice(MERCHANTS),
        "device_id": device_id,
        "amount": amount,
        "payment_method": random.choice(PAYMENT_METHODS),
        "location": random.choice(LOCATIONS),
        "timestamp": datetime.utcnow().isoformat()
    }