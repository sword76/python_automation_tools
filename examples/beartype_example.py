from beartype import beartype

@beartype
def process_data(count: int, names: list[str]):
    print(f"Обрабатываю {count} имен: {', '.join(names)}")

# This call will pass type checks
process_data(5, ["Alice", "Bob"])

# This call would raise BeartypeCallHintViolationError if uncommented
# process_data("5", ["Alice", "Bob"]) # count is str, expected int
# process_data(5, "Alice")       # names is str, expected list[str]