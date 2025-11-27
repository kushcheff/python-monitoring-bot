import psutil
import time
import os
from logger import get_logger

log = get_logger("security")

WATCH_DIR = "."

def list_processes():
    return {p.pid: p.info for p in psutil.process_iter(["name", "username"])}

def check_new_processes(prev, curr):
    new = set(curr.keys()) - set(prev.keys())
    for pid in new:
        log.warning(f"Новый процесс: {curr[pid]}")

def check_directory_changes(prev_files):
    curr_files = set(os.listdir(WATCH_DIR))
    new = curr_files - prev_files
    if new:
        log.warning(f"Новые файлы/изменения: {new}")
    return curr_files

if __name__ == "__main__":
    prev_proc = list_processes()
    prev_files = set(os.listdir(WATCH_DIR))

    while True:
        curr_proc = list_processes()
        check_new_processes(prev_proc, curr_proc)
        prev_proc = curr_proc

        prev_files = check_directory_changes(prev_files)

        time.sleep(5)

