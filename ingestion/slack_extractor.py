from datetime import datetime, timezone
import json
from pathlib import Path



def generate_slack_events():
    """Generate mock Slack developer activity events."""

    events = [
        {
            "event_id": 1,
            "developer": "developer_01",
            "channel": "general",
            "event_type": "message",
            "message": "Good morning team!",
            "timestamp": datetime.now(timezone.utc).isoformat()
        },
        {
            "event_id": 2,
            "developer": "developer_02",
            "channel": "development",
            "event_type": "message",
            "message": "Working on the new feature.",
            "timestamp": datetime.now(timezone.utc).isoformat()
        },
        {
            "event_id": 3,
            "developer": "developer_01",
            "channel": "alerts",
            "event_type": "notification",
            "message": "Build completed successfully.",
            "timestamp": datetime.now(timezone.utc).isoformat()
        }
    ]

    return events
def validate_events(events):
    """Validate required fields in Slack events."""

    required_fields = [
        "event_id",
        "developer",
        "channel",
        "event_type",
        "message",
        "timestamp"
    ]

    for event in events:
        for field in required_fields:
            if field not in event or event[field] is None:
                raise ValueError(
                    f"Missing or empty field: {field}"
                )

    print("Slack data validation passed.")

    return True


def save_events(events):
    """Save extracted Slack events as a JSON file."""

    output_dir = Path(__file__).resolve().parent.parent / "data" / "raw"
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "slack_events.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(events, file, indent=4)

    print(f"Successfully saved {len(events)} Slack events.")
    print(f"Output file: {output_file}")

def main():
    print("Starting Slack activity extraction...")

    events = generate_slack_events()

    validate_events(events)
    save_events(events)

    print("Slack activity extraction completed.")


if __name__ == "__main__":
    main()