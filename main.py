import os
from twilio.rest import Client
import helper
import json


account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token =  os.getenv("TWILIO_AUTH_TOKEN")
client = Client(account_sid, auth_token)




weekday = helper.weekday
current_time = helper.current_time



with open("timetable.json","r",encoding="utf-16") as time_table:
    data = json.load(time_table)

if weekday != 'HOLIDAY':
    total_classes = len(data[weekday])


    for class_ in range(total_classes):
        start_time = data[weekday][class_]['start']
        
    
        
        if current_time[0:2] == start_time[0:2]:
            
            class_start_time = int(start_time[3:]) - int(current_time[3:])
    
            
            if class_start_time < 10 and class_start_time > 0 : 
                
               subject = data[weekday][class_]['subject']
               room =  data[weekday][class_]['room']
               faculty = data[weekday][class_]['faculty']
               
               mess_ = f"Hello Vivek, today is {weekday}. Your class for {subject}, conducted by {faculty} in room {room}, will begin in {class_start_time} minutes."
    
            
            
                        
               message = client.messages.create(
                    body= mess_ ,
                    from_="+13606547194",
                    to="+917456996335",
                )
                        
                        
