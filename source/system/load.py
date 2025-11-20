from pathlib import Path

ROOT = Path(__file__).parents[2]


def load_system_prompt():
    system_prompt_path = ROOT / "source" / "system" / "source" / "SYSTEM_PROMPT.md"
    try:
        with open(system_prompt_path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: The file '{system_prompt_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
    return ""
