# Python Automation Tools from Habr Article

This repository contains examples and descriptions for 10 useful Python libraries for automating everyday tasks, as featured in the Habr article "[10 полезных Python-библиотек для автоматизации повседневных задач](https://habr.com/ru/articles/983158/)". These libraries help streamline various automation challenges, from enhancing terminal output to managing system processes and robust logging.

## Tools Overview and Examples

Here's a brief overview of each tool with links to their respective code examples.

### 1. tqdm
- **Description:** Provides fast, extensible progress bars for loops, showing processing speed and estimated time to completion. It helps visualize the progress of long-running operations.
- [Example Code](examples/tqdm_example.py)

### 2. Rich
- **Description:** A library for rich text and beautiful formatting in the terminal, including tables, syntax highlighting, colored logs, and more aesthetically pleasing progress bars.
- [Example Code](examples/rich_example.py)

### 3. Humanize
- **Description:** Converts numbers and dates into human-readable formats (e.g., bytes to megabytes, seconds to "an hour"). It supports localization for different languages.
- [Example Code](examples/humanize_example.py)

### 4. sh
- **Description:** A library that allows calling system utilities as if they were ordinary Python functions, simplifying subprocess management and handling command chaining and error reporting.
- [Example Code](examples/sh_example.py)

### 5. Watchdog
- **Description:** Monitors file system events, allowing scripts to react instantly to changes in specified directories (e.g., new files, modifications), avoiding inefficient polling.
- [Example Code](examples/watchdog_example.py)

### 6. Schedule
- **Description:** A human-friendly in-process scheduler for Python functions, enabling tasks to be run at specific intervals or times without external daemons like Crontab.
- [Example Code](examples/schedule_example.py)

### 7. python-dotenv
- **Description:** Facilitates loading environment variables from a `.env` file, preventing sensitive data like API keys or database passwords from being hardcoded directly into the codebase or committed to version control.
- [Example Code](examples/python_dotenv_example.py)

### 8. Beartype
- **Description:** An O(1) runtime type checker for Python, enforcing type hints at runtime with minimal performance overhead. It helps catch type-related bugs early.
- [Example Code](examples/beartype_example.py)

### 9. Loguru
- **Description:** A logging library that simplifies Python logging with a single-line setup, providing colorful, informative logs, automatic rotation, and error catching with detailed tracebacks.
- [Example Code](examples/loguru_example.py)

### 10. IceCream
- **Description:** A debugging tool that provides a more convenient alternative to `print()` statements. It automatically prints variable names, values, and the file/line number where `ic()` was called, making debugging output clearer.
- [Example Code](examples/icecream_example.py)
