from collections import deque

# PEAS:
# Performance: Correct service and a valid/short route
# Environment: University campus support departments
# Actuators: Display the destination, route, and guidance
# Sensors: Student's typed query
#
# Environment assumptions:
# Partially observable: the program only receives the text typed by the student.
# Deterministic: the same query and graph produce the same result.

# Campus support map (locations are connected by edges)
graph = {
    "Helpdesk": ["Registration", "IT Office"],
    "Registration": ["Accounts", "Examination"],
    "IT Office": ["Library"],
    "Accounts": [],
    "Examination": [],
    "Library": []
}


def bfs(start, goal):
    """Return the shortest path from start to goal using BFS."""
    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == goal:
            return path

        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None


def clean_text(query):
    """Convert text to lowercase and split it into words."""
    return query.lower().strip().split()


def find_service(query):
    """Match query words to a campus department using simple rules."""
    words = clean_text(query)

    if any(word in words for word in ["registration", "admission", "enroll"]):
        return "Registration"
    elif any(word in words for word in ["fee", "payment", "accounts"]):
        return "Accounts"
    elif any(word in words for word in ["exam", "result", "paper"]):
        return "Examination"
    elif any(word in words for word in ["computer", "internet", "wifi"]):
        return "IT Office"
    elif any(word in words for word in ["book", "library"]):
        return "Library"
    else:
        return None


def main():
    print("Welcome to Campus Helpdesk Assistant!")
    print("Example: I need help with registration")
    query = input("\nEnter your question: ")

    service = find_service(query)

    if service is None:
        print("\nSorry, I could not understand your query.")
        print("Please contact the campus helpdesk for further guidance.")
        return

    route = bfs("Helpdesk", service)

    print("\nService found:", service)
    if route:
        print("Route:", " -> ".join(route))
        print("Guidance: Please visit the", service, "department.")
    else:
        print("No route is currently available. Please contact the helpdesk.")


if __name__ == "__main__":
    main()
