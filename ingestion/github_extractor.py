
import json
from datetime import datetime, timezone
from pathlib import Path


def generate_github_events():
    """Generate mock GitHub developer activity events."""

    events = [
        {
            "event_id": 1,
            "developer": "developer_01",
            "repository": "cognistream",
            "event_type": "push",
            "commit_id": "abc123",
            "commit_message": "Initialize project structure",
            "timestamp": datetime.now(timezone.utc).isoformat()
        },
        {
            "event_id": 2,
            "developer": "developer_01",
            "repository": "cognistream",
            "event_type": "commit",
            "commit_id": "def456",
            "commit_message": "Add GitHub activity extractor",
            "timestamp": datetime.now(timezone.utc).isoformat()
        },
        {
            "event_id": 3,
            "developer": "developer_02",
            "repository": "sample-project",
            "event_type": "pull_request",
            "commit_id": None,
            "commit_message": "Submit feature implementation",
            "timestamp": datetime.now(timezone.utc).isoformat()
        }
    ]

    return events

def validate_events(events):
    """Validate required fields in GitHub events."""

    required_fields = [
        "event_id",
        "developer",
        "repository",
        "event_type",
        "timestamp"
    ]

    for event in events:
        for field in required_fields:
            if field not in event or event[field] is None:
                raise ValueError(
                    f"Missing or empty field: {field}"
                )

    print("Data validation passed.")
    return True


def save_events(events):
    """Save extracted events as a JSON file."""

    output_dir = Path(__file__).resolve().parent.parent / "data" / "raw"
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "github_events.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(events, file, indent=4)

    print(f"Successfully saved {len(events)} GitHub events.")
    print(f"Output file: {output_file}")


def main():
    print("Starting GitHub activity extraction...")

    events = generate_github_events()

    validate_events(events)
    save_events(events)

    print("GitHub activity extraction completed.")

if __name__ == "__main__":
    main()
