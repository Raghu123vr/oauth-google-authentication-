from rest_framework import serializers
from .models import Flight,booking



class BookingSerializer(serializers.ModelSerializer):

    class Meta:
        model =booking
        fields ='__all__'

class FlightSerializer(serializers.ModelSerializer):
    raghu=BookingSerializer(many=True,read_only=True)
    class Meta:
        model =Flight
        fields ='__all__'

