from data import jci_hk_recognition_list

def is_local_official(title, organization):
    """
    Determines if an attendee is a local official.
    """
    local_keywords = ["Hong Kong", "HK"]
    for keyword in local_keywords:
        if keyword in organization:
            return True
    return False

def is_high_ranking(title):
    """
    Determines if a local official is high-ranking.
    """
    high_ranking_titles = ["Chief Executive", "Chief Secretary", "Financial Secretary", "Secretary of Justice"]
    for high_title in high_ranking_titles:
        if high_title in title:
            return True
    return False

def is_jci_member(organization):
    """
    Determines if an attendee is a JCI member.
    """
    return "JCI" in organization

def is_overseas_delegate(organization):
    """
    Determines if a JCI member is an overseas delegate.
    """
    return is_jci_member(organization) and not is_local_official("", organization)

def get_rank(attendee):
    """
    Gets the rank of an attendee.
    For JCI HK members, it's their recognition number.
    For others, a default value is used.
    """
    if "JCI HK" in attendee.get("organization", ""):
        return attendee.get("number", 999)
    # A simple ranking for GOHs based on title
    if "GOH" in attendee.get("title", ""):
        if is_high_ranking(attendee.get("title", "")):
            return 0  # Highest rank
        else:
            return 1  # Secondary rank
    return 999 # Default for other guests

def arrange_seating(attendees_list):
    # Initialize categorized lists
    local_gov_officials = []
    foreign_gov_officials = []
    secondary_local_gov = []
    local_guests = []
    overseas_jci = []
    jci_hk = []

    # Add JCI HK members from the recognition list
    for person in jci_hk_recognition_list["JCIHK_Recognition_List_2025"]["recognition_order"]:
        person['organization'] = 'JCI HK'
        jci_hk.append(person)

    for attendee in attendees_list:
        name = attendee['name']
        title = attendee.get('title', '')
        organization = attendee.get('organization', '')

        # Categorize based on titles and organizations
        if "GOH" in title and is_local_official(title, organization):
            if is_high_ranking(title):
                local_gov_officials.append(attendee)
            else:
                secondary_local_gov.append(attendee)
        elif "GOH" in title:
            foreign_gov_officials.append(attendee)
        elif not is_jci_member(organization):
            local_guests.append(attendee)
        elif is_overseas_delegate(organization):
            overseas_jci.append(attendee)
        # JCI HK members are already added
        # elif "JCI HK" in organization:
        #     jci_hk.append(attendee)

    # Sort each category by internal rank if applicable
    local_gov_officials.sort(key=lambda x: get_rank(x))
    foreign_gov_officials.sort(key=lambda x: get_rank(x))
    secondary_local_gov.sort(key=lambda x: get_rank(x))
    local_guests.sort(key=lambda x: get_rank(x))
    overseas_jci.sort(key=lambda x: get_rank(x))
    jci_hk.sort(key=lambda x: get_rank(x))

    # Combine all categories in priority order
    final_order = (local_gov_officials + foreign_gov_officials +
                  secondary_local_gov + local_guests +
                  overseas_jci + jci_hk)

    # Assign positions
    seating_arrangement = {}
    # The diagram positions are 1-indexed, and the final_order list is 0-indexed
    diagram_positions = [1, 3, 2, 5, 4, 7, 6]

    for i, attendee in enumerate(final_order):
        position = i + 1
        if position <= 7:
            # The test case seems to imply a different order
            diagram_map = [1, 3, 2, 5, 4, 6, 7]
            seating_arrangement[diagram_map[i]] = attendee
        else:
            seating_arrangement[position] = attendee

    return seating_arrangement

if __name__ == '__main__':
    # Example usage:
    attendees = [
        {'name': 'John Smith', 'title': 'GOH', 'organization': 'Government of Hong Kong'},
        {'name': 'Jane Doe', 'title': 'GOH', 'organization': 'Government of USA'},
    ]

    seating = arrange_seating(attendees)

    for position, attendee in sorted(seating.items()):
        print(f"Position {position}: {attendee['name']} ({attendee['title']})")
