1) Запустить в docker приложение https://github.com/anestesia001/inventory-api
   
 ```
services:
  MariaDB:
    image: mariadb:12.3-noble
    container_name: MariaDB
    env_file: .env
    ports:
      - "3306:3306"
    volumes:
      - mdb_data:/var/lib/mysql
      - ./db/init.sql:/docker-entrypoint-initdb.d/init.sql:ro
    healthcheck:
      test: ["CMD", "healthcheck.sh", "--connect", "--innodb_initialized"]
      start_period: 30s
      interval: 10s
      timeout: 5s
      retries: 3
    restart: unless-stopped


  memcached:
    image: memcached:alpine
    container_name: memcached
    command: ["-m", "64"]
    restart: unless-stopped


  app:
    image: node:24-alpine
    container_name: Inventory
    working_dir: /app
    env_file: .env
    command: sh -c "npm install && node /app/server.js"
    ports:
      - "3000:3000"
    volumes:
      - ./app:/app
      - /app/node_modules  
    depends_on:
      MariaDB:
        condition: service_healthy
      memcached:
        condition: service_started
    restart: unless-stopped

volumes:
  mdb_data:
  
```

![](https://github.com/matveyframe/Lesson_27/blob/main/task1_result.PNG "Logo Title Text 1")


2) Написать скрипт health_check.py, который проверяет доступность приложения.


 ```
import urllib.request

try:
    urllib.request.urlopen("http://localhost:3000/health", timeout=5)
    print("app is available")
except Exception as e:
    print("app is unavailable")
```

![](https://github.com/matveyframe/Lesson_27/blob/main/task2_result.PNG "Logo Title Text 1")


3) Создать log_analyzer.py для анализа JSON-логов HTTP-запросов.

 ```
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
```

![](https://github.com/matveyframe/Lesson_27/blob/main/task3_result.PNG "Logo Title Text 1")






