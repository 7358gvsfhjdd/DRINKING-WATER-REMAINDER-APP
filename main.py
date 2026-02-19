#https://pypi.org/project/plyer/
#https://plyer.readthedocs.io/en/latest/

import time
from plyer import notification

while True:
    print ("Please sip some water!")
    notification.notify(title="Please drink some water",message = "You need to drink some water")
    time.sleep(60*60)