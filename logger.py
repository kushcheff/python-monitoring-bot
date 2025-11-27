import logging

def get_logger(name="my_logger"):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # Консоль
    console = logging.StreamHandler()
    console.setLevel(logging.DEBUG)
    console.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))

    # Файл
    file = logging.FileHandler("app.log")
    file.setLevel(logging.INFO)
    file.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))

    if not logger.handlers:
        logger.addHandler(console)
        logger.addHandler(file)

    return logger

if __name__ == "__main__":
    log = get_logger()
    log.info("Логгер работает!")

