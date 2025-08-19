from repository.event_repository import EventRepository
from repository.user_repository import UserRepository

class EventService:
    #singleton
    instance = None

    def __new__(cls):
        if not cls.instance:
            cls.instance = super(EventService, cls).__new__(cls)
        return cls.instance

    def get_all_events(self, user_id_list: list[str], start_time: int, end_time: int):
        for user_id in user_id_list:
            if UserRepository().get_user(user_id) is None:
                raise ValueError("User not found")

        return EventRepository().get_event(user_id_list, start_time, end_time)

    def create_event(self, event_data: dict):
        # created_by in participant list 
        try:
            if event_data['created_by'] not in event_data['participants']:  
                event_data['participants'].append(event_data['created_by'])

            # check for overlapping events 
            overlapping_events = EventRepository().get_event(event_data['participants'], event_data['start_time'], event_data['end_time'])
        
            if overlapping_events:
                raise ValueError("Event overlaps with existing events")

            return EventRepository().create_event(event_data)
        except Exception as e:
            raise ValueError(f"Missing required field: {e}")
