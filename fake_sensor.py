import random
import time
from logger import get_logger

log = get_logger("sensor")

def get_temperature():
    return round(random.uniform(20.0, 30.0), 2)

if __name__ == "__main__":
    while True:
        t = get_temperature()
        log.info(f"Температура: {t} °C")
        print(f"Температура: {t} °C")
        time.sleep(2)

