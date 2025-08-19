from service.event_service import EventService
from repository.user_repository import UserRepository

if __name__ == "__main__":
    # user u1
    user_u1 = UserRepository().create_user({"email": "user_u1@example.com", "name": "User U1"})

    user_u2 = UserRepository().create_user({"email": "user_u2@example.com", "name": "User U2"})

    user_u3 = UserRepository().create_user({"email": "user_u3@example.com", "name": "User U3"})

    user_u4 = UserRepository().create_user({"email": "user_u4@example.com", "name": "User U4"})

    event_service = EventService()
    # 1755561600 - 00:00
    # 1755647940 - 23:59

    t1 = 1755561600
    t2 = 1755647940
    all_events = event_service.get_all_events([user_u1.user_id, user_u2.user_id, user_u3.user_id], t1, t2 )
    print("expectation: [], event list reponse:", all_events)
    
    st1 = 1755619200 # 4pm
    et1 = 1755626400 # 5pm
    event_1 = event_service.create_event({
        "title": "New Event 1",
        "start_time": st1,
        "end_time": et1,
        "created_by": user_u1.user_id,
        "participants": []
    })

    all_events = event_service.get_all_events([user_u1.user_id], t1, t2)
    print("expectation: [event_1], event list reponse:", all_events[0].title)


    try:
        event_2 = event_service.create_event({
            "title": "New Event 2",
            "start_time": st1,
            "end_time": et1,
            "created_by": user_u2.user_id,
            "participants": [user_u1.user_id]
        })
    except Exception as e:
        print("Error occurred while creating event_2:", e)

    try:
        event_2 = event_service.create_event({
            "title": "New Event 2.1",
            "start_time": st1,
            "end_time": et1,
            "created_by": user_u1.user_id,
            "participants": [user_u2.user_id]
        })
    except Exception as e:
        print("Error occurred while creating event_2.1:", e)


    event_3 = event_service.create_event({
        "title": "New Event 3",
        "start_time": st1,
        "end_time": et1,
        "created_by": user_u3.user_id,
        "participants": [user_u2.user_id, user_u4.user_id]
    })

    all_events = event_service.get_all_events([user_u3.user_id], t1, t2)
    print("expectation: [event_3], event list reponse:", all_events[0].title)

    all_events = event_service.get_all_events([user_u4.user_id], t1, t2)
    print("expectation: [event_3], event list reponse:", all_events[0].title)


    event_3 = event_service.create_event({
        "title": "New Event 4",
        "start_time": 1755640800, # 10pm
        "end_time": 1755644400, #11pm
        "created_by": user_u3.user_id,
        "participants": [user_u2.user_id, user_u4.user_id]
    })


    all_events = event_service.get_all_events([user_u4.user_id], t1, t2)
    print(f"expectation: 2, event list reponse: {len(all_events)}, events are {[event.title for event in all_events]}")