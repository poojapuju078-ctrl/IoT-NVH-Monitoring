import pandas as pd
import random
import time
import os
from datetime import datetime

file_name = "nvh_data.csv"

if not os.path.exists(file_name):
    df = pd.DataFrame(columns=["Time","Vibration","Noise","Status"])
    df.to_csv(file_name,index=False)

while True:

    vibration = round(random.uniform(1,10),2)
    noise = round(random.uniform(40,100),2)

    if vibration > 7 or noise > 85:
        status = "ALERT"
    else:
        status = "NORMAL"

    data = {
        "Time":datetime.now(),
        "Vibration":vibration,
        "Noise":noise,
        "Status":status
    }

    df = pd.DataFrame([data])

    df.to_csv(
        file_name,
        mode="a",
        header=False,
        index=False
    )

    print(data)

    time.sleep(2)