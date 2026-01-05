from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Note

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id","username","password"] # fields you want to searlize
        extra_kwargs = {"password": {"write_only":True}} # telling django accept password but don't return it

    def create(self,validate_data): # validate_date -> returned by serializer after doing the checks
        user = User.objects.create_user(**validate_data) #**validate_data -> ** is splitting up the keyword arguments
        return user
    


# 
class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model= Note
        fields =["id","title","content","created_at","author"]
        extra_kwargs ={"author":{"read_only":True}}