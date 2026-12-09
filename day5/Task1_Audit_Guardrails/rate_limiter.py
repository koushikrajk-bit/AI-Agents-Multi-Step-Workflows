
import time
from collections import defaultdict, deque


class RateLimiter:
    def __init__(self, max_requests=5, window_seconds=60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.user_requests = defaultdict(deque)

    def allow_request(self, user_id):
        now = time.monotonic()
        requests = self.user_requests[user_id]

        # Remove requests outside the time window.
        while requests and now - requests[0] >= self.window_seconds:
            requests.popleft()

        if len(requests) >= self.max_requests:
            return False

        requests.append(now)
        return True


if __name__ == "__main__":
    limiter = RateLimiter(max_requests=5, window_seconds=60)

    user = "sales_user_1"

    print("RATE LIMIT TEST")

    for attempt in range(1, 7):
        allowed = limiter.allow_request(user)

        print(
            f"Request {attempt}:",
            "ALLOWED" if allowed else "BLOCKED"
        )

    # Different users have independent limits.
    print(
        "Second user:",
        "ALLOWED" if limiter.allow_request("sales_user_2")
        else "BLOCKED"
    )
