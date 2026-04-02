from rest_framework import serializers
from .models import User, Lead, Deal

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '_all_'

class LeadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lead
        fields = '_all_'

class DealSerializer(serializers.ModelSerializer):
    class Meta:
        model = Deal
        fields = '_all_'