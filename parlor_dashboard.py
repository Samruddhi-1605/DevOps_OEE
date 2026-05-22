from datetime import datetime

def update_dashboard():

    current_time = datetime.now()

    print("\n========== PARLOR DASHBOARD ==========")
    print("Monitoring Status : ACTIVE")
    print("Incident Received : YES")
    print("Severity Level    : HIGH")
    print("Dashboard Updated :", current_time)
    print("======================================\n")

    with open("incident_log.txt", "a") as file:

        file.write(
            f"\n[{current_time}] "
            f"PARLOR DASHBOARD UPDATED"
        )