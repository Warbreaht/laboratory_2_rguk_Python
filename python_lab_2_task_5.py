from datetime import *

events = [
    {"title": "Math", "start": "09:00", "end": "10:30"},
    {"title": "English", "start": "10:00", "end": "11:00"},
]


def parse_time(time_str):
    return datetime.strptime(time_str, "%H:%M").time()


for event in events:
    start_time = parse_time(event["start"])
    end_time = parse_time(event["end"])
    if start_time >= end_time:
        raise ValueError(
            f"The '{event['title']}' event has an incorrect time (start is later than end)"
        )

conflicts = []

for i in range(len(events)):
    for j in range(i + 1, len(events)):
        e1_start = parse_time(events[i]["start"])
        e1_end = parse_time(events[i]["end"])
        e2_start = parse_time(events[j]["start"])
        e2_end = parse_time(events[j]["end"])

        if not ((e1_end <= e2_start) or (e2_end <= e2_start)):
            conflicts.append((events[i], events[j]))

if conflicts:
    conflicts_message = "\n".join(
        f"Conflict: {ev1['title']} ({ev1['start']}-{ev1['end']}) and {ev2['title']} ({ev2['start']}-{ev2['end']})"
        for ev1, ev2 in conflicts
    )
else:
    conflicts_message = "Not conflict"

print(conflicts_message)

sorted_events = sorted(events, key=lambda x: x["start"])

print("\nList of events sorted by start:")
for event in sorted_events:
    print(f"{event['title']}: {event['start']}–{event['end']}")
