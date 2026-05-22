from datetime import datetime

def send_alert():

    current_time = datetime.now()

    print("\n========== OPSGENIE ALERT ==========")
    print("Priority : P1")
    print("Status   : CRITICAL")
    print("Message  : Website Failure Detected")
    print("Time     :", current_time)
    print("Incident Ticket Created Successfully")
    print("====================================\n")

    with open("incident_log.txt", "a") as file:

        file.write(
            f"\n[{current_time}] "
            f"P1 CRITICAL - Website Failure Detected"
        )