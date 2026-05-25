from django.shortcuts import render
from django.http import HttpResponse
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Flight,booking
from .serializers import FlightSerializer,BookingSerializer
from rest_framework import generics

def home(request):
    
      
    return HttpResponse(f"you are not logged in")

class FLIGHT(generics.ListCreateAPIView):
    queryset=Flight.objects.all()
    serializer_class=FlightSerializer
class BOOK(generics.ListCreateAPIView):
    queryset=booking.objects.all()
    serializer_class=BookingSerializer
# Create your views here.
class FLIGHTPK(generics.RetrieveUpdateDestroyAPIView):
    queryset=Flight.objects.all()
    serializer_class=FlightSerializer
    lookup_field="pk"
def  ragh(request):
    b=booking.objects.select_related('flight')
    for s in b:
        print(s.name,s.flight.f)
    return HttpResponse("looking in terminal")
def  jaya(request):
    b=Flight.objects.prefetch_related('raghu')
    for s in b:
        print(s.f)
        for i in s.raghu.all():
            print(i.name)
    return HttpResponse("looking in terminal")
