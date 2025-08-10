import os
import caldav
from datetime import datetime, timedelta

def get_icloud_events():
    url = 'https://caldav.icloud.com/'
    username = os.environ.get('APPLE_ID')
    password = os.environ.get('APP_PASSWORD')

    try:
        client = caldav.DAVClient(url, username=username, password=password)
        principal = client.principal()
        calendars = principal.calendars()

        if not calendars:
            return "No calendars found."

        today = datetime.now()
        tomorrow = today + timedelta(days=1)
        events = []

        for calendar in calendars:
            results = calendar.date_search(start=today, end=tomorrow)
            for event in results:
                summary = event.vobject_instance.vevent.summary.value
                dt = event.vobject_instance.vevent.dtstart.value
                events.append(f"{summary} at {dt.strftime('%H:%M')}")
        return "\n".join(events) if events else "Du hast heute keine Termine."
    except Exception as e:
        print(f"Error fetching calendar events: {e}")
        return "Fehler beim Abrufen der Termine."
