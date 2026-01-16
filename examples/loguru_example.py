from loguru import logger

# Configure logger to write to a file with rotation and compression
# Check 'debug.log' and 'debug.<timestamp>.zip' files after running.
logger.add("debug.log", rotation="500 MB", compression="zip")

logger.info("Скрипт запущен")
logger.debug("Это отладочное сообщение")
logger.warning("Обнаружено потенциальное проблему.")
logger.error("Что-то пошло не так!")

@logger.catch
def critical_function():
    print("Выполняем критическую функцию...")
    return 1 / 0  # This will cause an error and Loguru will catch it

critical_function()

logger.info("Скрипт завершен")