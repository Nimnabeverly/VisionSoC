from datetime import datetime

def log_alert(event="Emergency Button Pressed"):
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    log_message = f"[{time_now}] {event}\n"
    
    with open("alert_log.txt", "a") as file:
        file.write(log_message)

    print("Alert logged successfully!")

# Example usage
if __name__ == "__main__":
    log_alert()