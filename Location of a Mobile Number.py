import phonenumbers
from phonenumbers import geocoder   
import time, random

def start_phone_tracer(traget):
    print(f"[+] PhoneTracer v2.1 - OSINT")
    print(f"[*] Target: {traget}")
    print(f"[*] Initializing tracer...")
    p = phonenumbers.parse(traget, None)
    r = geocoder.description_for_number(p, "en")
    print(f"[+] Location: {r}")
    print(f"[+] Trace Completed Successfully.")
start_phone_tracer("+923436601568")  # Replace with the target phone number