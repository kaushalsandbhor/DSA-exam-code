# Real-time event processing system using a queue (FIFO)
from collections import deque

event_queue = deque()

def add_event(event):                       # enqueue: add at the rear
    event_queue.append(event)
    print("Event added:", event)

def process_event():                        # dequeue: remove from the front
    if len(event_queue) == 0:
        print("No events to process.")
    else:
        event = event_queue.popleft()
        print("Processing event:", event)

def display_events():                       # traversal: front to rear
    if len(event_queue) == 0:
        print("No pending events.")
    else:
        print("Pending events (front -> rear):")
        for i, event in enumerate(event_queue, start=1):
            print(i, ".", event)

def cancel_event(event):                    # delete a specific unprocessed event
    if event in event_queue:
        event_queue.remove(event)
        print("Event cancelled:", event)
    else:
        print("Event not found or already processed.")

# -------- Main Program --------
while True:
    print("\n1.Add Event  2.Process Event  3.Display Pending  4.Cancel Event  5.Exit")
    ch = input("Enter choice: ")

    if ch == '1':
        e = input("Enter event name: ")
        add_event(e)
    elif ch == '2':
        process_event()
    elif ch == '3':
        display_events()
    elif ch == '4':
        e = input("Enter event name to cancel: ")
        cancel_event(e)
    elif ch == '5':
        print("Exiting...")
        break
    else:
        print("Invalid choice.")
