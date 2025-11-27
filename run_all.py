# run_all.py
import threading
import fake_sensor
import system_monitor
import security_monitor
import bot
from logger import get_logger
from api import app  # Flask

log = get_logger("run_all")

# Функции для потоков
def run_sensor():
    fake_sensor_main = getattr(fake_sensor, "main", None)
    if fake_sensor_main:
        fake_sensor_main()

def run_system_monitor():
    system_monitor_main = getattr(system_monitor, "main", None)
    if system_monitor_main:
        system_monitor_main()

def run_security_monitor():
    security_monitor_main = getattr(security_monitor, "main", None)
    if security_monitor_main:
        security_monitor_main()

# Запускаем потоки
threads = [
    threading.Thread(target=run_sensor),
    threading.Thread(target=run_system_monitor),
    threading.Thread(target=run_security_monitor),
]

for t in threads:
    t.start()

log.info("Потоки сервисов запущены")

# Запускаем Flask в отдельном потоке
threading.Thread(target=lambda: app.run(port=5000)).start()

# Запускаем Telegram-бота в основном потоке
bot.main()
