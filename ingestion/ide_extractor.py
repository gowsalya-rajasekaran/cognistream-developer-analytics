from datetime import datetime, timezone
import json
from pathlib import Path

def generate_ide_events():
    events = [
        {
            "event_id": "IDE001",
            "developer": "developer_01",
            "activity_type": "file_open",
            "file_name": "App.jsx",
            "programming_language": "JavaScript",
            "timestamp": datetime.now(timezone.utc).isoformat()
        },
        {
            "event_id": "IDE002",
            "developer": "developer_01",
            "activity_type": "code_edit",
            "file_name": "github_extractor.py",
            "programming_language": "Python",
            "timestamp": datetime.now(timezone.utc).isoformat()
        },
        {
            "event_id": "IDE003",
            "developer": "developer_01",
            "activity_type": "terminal_command",
            "file_name": "main.py",
            "programming_language": "Python",
            "timestamp": datetime.now(timezone.utc).isoformat()
        }
    ]

    return events

def validate_events(events):
    required_fields = [
        "event_id",
        "developer",
        "activity_type",
        "file_name",
        "programming_language",
        "timestamp"
    ]

    for event in events:
        for field in required_fields:
            if field not in event or event[field] is None or event[field] == "":
                raise ValueError(f"Missing or empty field: {field}")

    print("IDE data validation passed.")
    return True
    
def save_events(events):
    output_dir = Path(__file__).resolve().parent.parent / "data" / "raw"
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "ide_events.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(events, file, indent=4)

    print(f"Successfully saved {len(events)} IDE events.")
    print(f"Output file: {output_file}")

def main():
    print("Starting IDE activity extraction...")

    events = generate_ide_events()

    validate_events(events)

    save_events(events)

    print("IDE activity extraction completed.")


if __name__ == "__main__":
    main()