import datetime

def log_event(event_name):

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


    print(f"[{timestamp}] EVENT: {event_name}")