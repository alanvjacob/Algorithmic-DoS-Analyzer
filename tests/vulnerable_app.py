import typing
import json

# Simulated User Data
USER_DATABASE = ["user1@example.com", "admin@example.com", "guest@example.com"]

# 1. Vulnerability: Expensive Lookup inside a loop (O(N^2) if database is large)
def process_user_batch(user_batch: typing.List[str]):
    """
    Simulates taking a batch of user emails and checking if they exist in the DB.
    Because USER_DATABASE is a list, the `in` operation is O(N).
    Inside an O(M) loop, this is O(M*N).
    """
    found_users = []
    for user_email in user_batch:
        if user_email in USER_DATABASE:
            found_users.append(user_email)
    return found_users

# 2. Vulnerability: Nested loops over user input (O(N^2) or O(N^3) etc.)
def calculate_cross_correlation(data_points: list):
    """
    Simulates calculating something across all pairs of user-provided points.
    If the attacker sends 10,000 points, it loops 10,000 * 10,000 times (100 million).
    """
    results = []
    for i in range(len(data_points)):
        for j in range(len(data_points)):
            if i != j:
                results.append(data_points[i] * data_points[j])
    return results

# 3. Vulnerability: Unbounded recursion based on input (O(N) stack frames)
def parse_nested_payload(payload_dict: dict, max_depth: int = 100):
    """
    Recursively parses a JSON payload. If an attacker sends deeply nested JSON,
    it could trigger a RecursionError.
    """
    parsed = {}
    for key, value in payload_dict.items():
        if isinstance(value, dict):
            # Missing depth check could cause DoS!
            parsed[key] = parse_nested_payload(value)
        else:
            parsed[key] = str(value)
    return parsed

def main():
    # Example mock server endpoint logic
    payload = "{}"
    data = json.loads(payload)
    parse_nested_payload(data)

if __name__ == "__main__":
    main()
