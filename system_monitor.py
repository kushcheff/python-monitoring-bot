import psutil
import time
from logger import get_logger

log = get_logger("system")

def get_system_info():
    return {
        "cpu": psutil.cpu_percent(),
        "ram": psutil.virtual_memory().percent,
        "uptime": time.time() - psutil.boot_time()
    }

if __name__ == "__main__":
    while True:
        info = get_system_info()
        log.info(info)
        print(info)
        time.sleep(3)

