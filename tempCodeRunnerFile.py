import os
from twilio.rest import Client
import helper
import json


account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token =  os.getenv("TWILIO_AUTH_TOKEN")
client = Client(account_sid, auth_token)




weekday = helper.weekday
current_time = helper.current_time

print(current_time)

