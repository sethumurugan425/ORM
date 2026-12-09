from django.shortcuts import render
from .models import Vehicle

def vehicle_list(request):
    vehicles = Vehicle.objects.all()
    return render(request, 'vehicle_management_sys/vehicle_list.html', {'vehicles': vehicles})
