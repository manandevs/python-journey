from pathlib import Path

# Exercise: Finally Block
base_dir = Path(__file__).resolve().parent


def read_file_safely(file_path: Path) -> None:
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
            print(f"Contents of {file_path.name}:\n{content}")
    except FileNotFoundError:
        print(f"Error: '{file_path.name}' was not found.")
    except OSError as exc:
        print(f"I/O error while reading '{file_path.name}': {exc}")
    finally:
        print(f"Finished attempt for: {file_path.name}\n")


existing_file = base_dir / "sample.txt"
existing_file.write_text("Hello from finally exercise.\n", encoding="utf-8")

missing_file = base_dir / "does_not_exist.txt"

read_file_safely(existing_file)
read_file_safely(missing_file)