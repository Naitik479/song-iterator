import sys
import time
from time import sleep 

color_start = "\033[96m" 
color_end = "\033[0m"
def printlyrics():
    lines = [
        ("Baby, who cares?", 0.08),
        ("But I know you care", 0.09),
        ("Bring it over to my place", 0.08),
        ("You don't know what you did", 0.05),
        ("did to me", 0.13),
        ("Your body lightweight", 0.08),
        ("speaks to me", 0.11),
        ("I don't know what you did", 0.05),
    ]
    for text, delay in lines:
        for char in text:
            sys.stdout.write(f"{color_start}{char}{color_end}")
            sys.stdout.flush() 
            time.sleep(delay)
        
        print()
        time.sleep(0.5) 
        
printlyrics()