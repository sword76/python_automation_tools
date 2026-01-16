# NOTE: This script requires a directory named 'my_folder' to exist
# in the same location where this script is executed.
# Create it with: mkdir my_folder
# The script will run indefinitely until interrupted (Ctrl+C).

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class MyHandler(FileSystemEventHandler):
    def on_created(self, event):
        print(f"Обнаружен новый файл: {event.src_path}")

observer = Observer()
observer.schedule(MyHandler(), path='./my_folder', recursive=False)
observer.start()

try:
    while True:
        pass
except KeyboardInterrupt:
    observer.stop()
observer.join() # Wait until the observer terminates