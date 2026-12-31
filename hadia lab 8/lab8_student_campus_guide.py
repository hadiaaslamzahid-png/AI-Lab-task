from collections import deque

# PEAS:
# Performance: Correctly identify a campus service and show a valid route.
# Environment: University campus and its support departments.
# Actuators: Display the service, route, and response.
# Sensors: The student's typed query.
#
# Environment assumptions:
# Partially observable: the program only receives the student's written query.
# Deterministic: the same query and campus map give the same result.

# Campus map: each connection is an edge between two locations.
campus_map = {
    "Helpdesk": ["Registration", "IT Office"],
    "Registration": ["Accounts", "Examination"],
    "IT Office": ["Library"],
    "Accounts": [],
    "Examination": [],
    "Library": []
}

# Keywords and responses for each campus service.
services = {
    "Registration": {
        "keywords": ["registration", "admission", "enroll"],
        "response": "Please visit the Registration department for admission or enrollment help."
    },
    "Accounts": {
        "keywords": ["fee", "payment", "accounts"],
        "response": "Please visit the Accounts department for fee and payment questions."
    },
    "Examination": {
        "keywords": ["exam", "result", "paper"],
        "response": "Please visit the Examination department for exam or result information."
    },
    "IT Office": {
        "keywords": ["computer", "internet", "wifi"],
        "response": "Please visit the IT Office for computer or internet support."
    },
    "Library": {
        "keywords": ["book", "library"],
        "response": "Please visit the Library for books and library-related help."
    }
}


def clean_and_tokenize(query):
    """Normalize the query and split it into words."""
    return query.lower().strip().replace("?", "").replace(",", "").split()


def identify_service(query):
    """Find a service by matching query words with its keywords."""
    words = clean_and_tokenize(query)

    for service, details in services.items():
        if any(keyword in words for keyword in details["keywords"]):
            return service

    return None


def bfs(start, goal):
    """Find a shortest route in the unweighted campus graph."""
    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == goal:
            return path

        for neighbor in campus_map.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None


def main():
    print("Welcome to Student Campus Guide!")
    query = input("Enter your question: ")

    service = identify_service(query)

    if service is None:
        print("Sorry, I could not identify the service.")
        print("Please contact the campus helpdesk for further guidance.")
        return

    route = bfs("Helpdesk", service)

    print("\nService:", service)
    if route:
        print("Route:", " -> ".join(route))
        print("Response:", services[service]["response"])
    else:
        print("No route is available. Please contact the helpdesk.")


if __name__ == "__main__":
    main()
