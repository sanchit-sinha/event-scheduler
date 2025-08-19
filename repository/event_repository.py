from enum import Enum
from models.user import User
from core.factory.event_factory import EventFactory

class EventRepository:
    # singleton
    instance = None
    __event_store = {}
    __user_event_map = {} # userid = [eventid]

    def __new__(cls):
        if not cls.instance:
            cls.instance = super(EventRepository, cls).__new__(cls)
        return cls.instance

    def create_event(self, event_data):
        event = EventFactory().create_event(event_data)
        EventRepository.__event_store[event.event_id] = event

        for participant in event.participants:
            if participant not in EventRepository.__user_event_map:
                EventRepository.__user_event_map[participant] = []
            EventRepository.__user_event_map[participant].append(event.event_id)

        return event
    
    def get_event(self, user_id: list[str], start_time: int, end_time: int):
        event_ids = set()
        for uid in user_id:
            event_ids.update(EventRepository.__user_event_map.get(uid, []))

        overlapping_event_list = []
        for event_id in event_ids:
            if event_id not in EventRepository.__event_store:
                print(f"Event {event_id} not found")
                continue

            event = EventRepository.__event_store[event_id]
            if not (start_time > event.end_time or end_time < event.start_time):
                overlapping_event_list.append(event)

        return overlapping_event_list
