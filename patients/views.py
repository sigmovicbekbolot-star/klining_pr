from django.shortcuts import render
from patients.models import Patient
import json

def calendar_view(request):
    appointments = Patient.objects.all()
    events = []

    for app in appointments:
        if app.appointment_date and app.appointment_time:
            events.append({
                "title": f"{app.full_name} – {app.doctor.full_name if app.doctor else 'Не указан'}",
                "start": f"{app.appointment_date}T{app.appointment_time}",
                "allDay": False
            })

    return render(request, "patients/calendar.html", {"events": json.dumps(events)})
