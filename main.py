from selenium_test import run_test
from opsgenie_simulator import send_alert
from parlor_dashboard import update_dashboard

print("\nStarting DevOps Monitoring Pipeline...\n")

status = run_test()

if status:

    print("\nSYSTEM HEALTHY\n")

else:

    print("\nFAILURE DETECTED\n")

    send_alert()

    update_dashboard()