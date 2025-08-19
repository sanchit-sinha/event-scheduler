
from models.event import SingleInstanceEvent

class EventFactory:
    instance = None
    def __new__(cls):
        if not cls.instance:
            cls.instance = super(EventFactory, cls).__new__(cls)
        return cls.instance

    # todo: extend to recurring later
    def create_event(self, event_data):
        return SingleInstanceEvent(**event_data)
