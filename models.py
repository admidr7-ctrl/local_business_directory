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
