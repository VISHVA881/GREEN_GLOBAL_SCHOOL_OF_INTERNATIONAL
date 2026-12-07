"""Start every service and the gateway:  python run_all.py   (Ctrl+C stops them)"""
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).parent
NAMES = ["auth", "student", "teacher", "course", "attendance", "exam", "fees", "notification"]
apps = [(ROOT / "services" / f"{name}-service", 8001 + i) for i, name in enumerate(NAMES)]
apps.append((next((ROOT / "APIGATEWAYS").rglob("main.py")).parent, 8000))

processes = [
    subprocess.Popen([sys.executable, "-m", "uvicorn", "main:app", "--port", str(port)], cwd=folder)
    for folder, port in apps
]
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    pass
finally:
    for process in processes:
        process.terminate()
