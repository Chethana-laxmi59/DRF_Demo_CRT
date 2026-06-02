from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'     #if u want to serialize all fields then give like this
        #fields = ('name','phone') use like this if u want to serialize for particular fields


    def validate_name(self,value):
        data=Student.objects.filter(name=value)
        if data.exists():
            raise serializers.ValidationError("Name is already exists")
        return value

    def validate_phone(self,value):
        data=Student.objects.filter(phone=value)
        if not value.startswith("+91"):
            raise serializers.ValidationError("Phone number must start with +91")
        if data.exists():
            raise serializers.ValidationError("Phone is already exists")
        return value

    