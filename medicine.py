from datetime import datetime
import time
from plyer import notification
medicines=[]

def medicine():
    while True:
        
       name=input("Enter medicine name (or 'done') :")
       if name.lower()=="done":
               break  
       time=input ("Enter the time:")

       medicines.append({
        "Name":name,
        "Time":time
      })
medicine()
 
       
notified=set()

while True:
   curret_time=datetime.now().strftime("%H:%M")
   for med in medicines: 
     key=(med['Name'],med['Time']) 
     if med['Time']==curret_time and key not in notified:
        notification.notify(
           title="Medicine remainder",
           message=f"its time to take {med['Name']}",
           timeout=20
         )
        notified.add(key)
   time.sleep(10)
    
