# shop/views.py
from django.http import JsonResponse

def health_check(request):
    return JsonResponse({
        "status": "Healthy", 
        "project": "Muzhubit API",
        "message": "Все працює!"
    })