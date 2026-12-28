import os
line = "Sorry I'm late - my alarm filed for divorce, took the snooze button in the settlement, and left me with custody of Monday."
os.makedirs('/output', exist_ok=True)
open('/output/entry.txt', 'w', encoding='utf-8').write(line)
print(line)
