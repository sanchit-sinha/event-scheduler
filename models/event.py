from models.user import User
from abc import ABC

class SingleInstanceEvent(ABC):
    def __init__(self, title: str, start_time: int, end_time: int, created_by: str, participants: list[str]):
        self.event_id = f"{title}_{start_time}_{end_time}"
        self.title = title
        self.start_time = start_time
        self.end_time = end_time
        self.created_by = created_by

        if participants is None:
            self.participants = []
        else:
            self.participants = participants



# we can extend for future use 
class RecurringEvent(SingleInstanceEvent):
    def __init__(self, title: str, start_time: int, end_time: int, created_by: User, participants: list[User], recurrence_rule: str):
        super().__init__(title, start_time, end_time, created_by, participants)
        self.recurrence_rule = recurrence_rule

