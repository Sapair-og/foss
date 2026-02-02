from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Dataset, Equipment


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class EquipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipment
        fields = ['id', 'equipment_name', 'equipment_type', 'flowrate', 'pressure', 'temperature']


class DatasetSerializer(serializers.ModelSerializer):
    equipments = EquipmentSerializer(many=True, read_only=True)
    uploaded_by_username = serializers.CharField(source='uploaded_by.username', read_only=True)
    
    class Meta:
        model = Dataset
        fields = ['id', 'name', 'uploaded_at', 'uploaded_by', 'uploaded_by_username', 
                  'file_path', 'total_records', 'summary_data', 'equipments']
        read_only_fields = ['uploaded_at', 'total_records', 'summary_data']


class DatasetListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for listing datasets"""
    uploaded_by_username = serializers.CharField(source='uploaded_by.username', read_only=True)
    
    class Meta:
        model = Dataset
        fields = ['id', 'name', 'uploaded_at', 'uploaded_by_username', 'total_records']


class FileUploadSerializer(serializers.Serializer):
    file = serializers.FileField()
    name = serializers.CharField(max_length=255, required=False)
