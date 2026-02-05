from rest_framework import serializers
from lead.models import Lead
from django.contrib.auth.models import User

class LeadSerializer(serializers.ModelSerializer):

    class Meta:
        model = Lead
        fields = "__all__"
        read_only_fields = [
            'lead_id',
            'owner',
            'created_date',
            'updated_date',
        ]
    

class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User
        fields = ["id","username","email","password"]
        

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)