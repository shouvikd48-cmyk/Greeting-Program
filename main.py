# Greeting program
import time
hrs = int(time.strftime("%H"))

if hrs >= 0 and hrs < 12:
    print("Good Morning Sir")
elif hrs >= 12 and hrs < 17:
    print("Good Afternoon Sir")
elif hrs >= 17:
    print("Good Night Sir")
         