from datetime import datetime
from plyer import notification
import time
medicines=[]
def reminder():
    while True:
        name=input("Enter medicine name (or 'done):")
        if name.lower()=='done':
            break
        time=input("Enter medicine time:")
        medicines.append({
            "name":name,
            "time":time
        })
reminder()

notified=set()
while True:
    current_time=datetime.now().strftime("%H:%M")
    for med in medicines:
        key=(med["name"],med["time"])
        if med["time"]==current_time and key not in notified:
            notification.notify(
                title="Medicine Reminder",
                message=f"It,s time to take{med['name']}",
                timeout=20
            )
            notified.add(key)
    time.sleep(10)
