import json
import subprocess
import os

result = subprocess.run(
    ["docker", "compose", "logs", "app"],
    capture_output=True,
    text=True,
    encoding="utf-8",
)

if result.returncode != 0:
    print("Failed to retrieve logs:", result.stderr)
    raise SystemExit(1)

with open("/tmp/app.log", "w", encoding="utf-8") as f:
    f.write(result.stdout)
os.chmod("/tmp/app.log", 0o644)

total = 0
errors = 0

for line in open("/tmp/app.log"):
    if '"status"' in line:
        data = json.loads(line[line.find("{"):])
        total += 1
        if data["status"] >= 400:
            errors += 1

print("Total requests:", total)
print("Errors:", errors)