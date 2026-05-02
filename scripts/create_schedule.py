import json
import csv
from datetime import datetime, timedelta

with open("../captions/captions.json") as f:
    captions = json.load(f)

start_time = datetime.now()

with open("../schedule.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["file", "caption", "scheduled_time"])
    
    for i, (file, caption) in enumerate(captions.items()):
        scheduled = start_time + timedelta(hours=i*6)
        writer.writerow([file, caption, scheduled.isoformat()])

print("Schedule created.")
