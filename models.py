from datetime import datetime
from collections import deque
class Business:
    def __init__(self, name, category, location):
        self.name = name
        self.category = category
        self.location = location
        self.created_at = datetime.now()

    def display_info(self):
        return f"{self.name} - {self.category} ({self.location})"
    
class BusinessDirectory:
    def __init__(self):
        self.businesses = []
        self.recent_queue = deque()  # FIFO Queue
    def add_business(self, business):
        self.businesses.append(business)

        # Add to queue (recently added)
        self.recent_queue.append(business)

        # Limit queue to last 5
        if len(self.recent_queue) > 5:
            self.recent_queue.popleft()

    def get_all_businesses(self):
        return self.businesses

    def get_recent_businesses(self):
        return list(self.recent_queue)
