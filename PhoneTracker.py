import phonenumbers
from phonenumbers import geocoder
import time, random

def start_phone_tracer(target):
    print(f"[*] Target : {target}")
    print(f"[*] Initiating trace... ")
    
    p = phonenumbers.parse(target, None)
    r = geocoder.description_for_number(p, "en") 
    
    print(f"[+] Location: {r}")
    print("[+] Trace complete")

start_phone_tracer("+30 6966666666")
# Or do a for loop for phone numbers in file
# Where we can import a file

