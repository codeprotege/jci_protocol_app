# Seating Priority Arrangement System

This system arranges attendees for an event based on a predefined priority hierarchy and a specific seating pattern.

## Priority Logic

The priority hierarchy is as follows:

1.  **Local Government Officials (GOHs)** - High-ranking officials from Hong Kong.
2.  **Other Countries' GOHs (non-JCI members)** - Government officials from other countries.
3.  **Local GOHs (secondary tier)** - Other local government officials.
4.  **Local Guests (non-GOH)** - Non-government guests from Hong Kong.
5.  **Overseas Delegates (JCI members)** - JCI members from outside of Hong Kong.
6.  **JCI HK members** - Members of JCI Hong Kong, ranked according to the official recognition list.

## Seating Arrangement

The seating arrangement follows a specific pattern for the first 7 seats, with position 1 being the most important. Subsequent seats are arranged outwards.

-   **Position 1**: Highest priority guest.
-   **Positions 2 & 3**: Next highest priority, flanking position 1.
-   **Positions 4 & 5**: And so on.
-   **Positions 8 onwards**: Arranged in ascending order.

## How to Use

1.  **Provide Attendee List**: The system takes a list of attendees as input. Each attendee should be a dictionary with the following keys:
    *   `name`: The attendee's name (required).
    *   `title`: The attendee's title (e.g., "GOH, Chief Executive").
    *   `organization`: The organization the attendee belongs to (e.g., "Government of Hong Kong").

2.  **Run the System**: The `arrange_seating` function in `seating_system/main.py` will process the list and return a dictionary representing the seating arrangement.

### Example

```python
from seating_system.main import arrange_seating

attendees = [
    {'name': 'John Smith', 'title': 'GOH, Chief Executive', 'organization': 'Government of Hong Kong'},
    {'name': 'Jane Doe', 'title': 'GOH', 'organization': 'Government of USA'},
    {'name': 'Peter Pan', 'title': 'Delegate', 'organization': 'JCI Japan'},
]

seating = arrange_seating(attendees)

for position, attendee in sorted(seating.items()):
    print(f"Position {position}: {attendee['name']} ({attendee['title']})")
```

## Running Tests

To run the test suite, execute the following command from the root directory:

```bash
export PYTHONPATH=$PYTHONPATH:$(pwd)/seating_system
python3 -m unittest seating_system/test_main.py
```
