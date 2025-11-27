from rest_framework import serializers
from . models import passenger_details
class passenger_s(serializers.ModelSerializer):
    class Meta:
        model=passenger_details
        fields="__all__"

