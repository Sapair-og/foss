from django.db import models
from django.contrib.auth.models import User
import json


class Dataset(models.Model):
    """Model to store uploaded dataset information"""
    name = models.CharField(max_length=255)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    file_path = models.FileField(upload_to='datasets/')
    total_records = models.IntegerField(default=0)
    summary_data = models.JSONField(default=dict)
    
    class Meta:
        ordering = ['-uploaded_at']
        
    def __str__(self):
        return f"{self.name} - {self.uploaded_at.strftime('%Y-%m-%d %H:%M')}"
    
    @classmethod
    def keep_last_five(cls):
        """Keep only the last 5 datasets"""
        datasets = cls.objects.all()
        if datasets.count() > 5:
            # Delete older datasets beyond the 5th
            to_delete = datasets[5:]
            for dataset in to_delete:
                # Delete the file as well
                if dataset.file_path:
                    dataset.file_path.delete()
                dataset.delete()


class Equipment(models.Model):
    """Model to store individual equipment data"""
    dataset = models.ForeignKey(Dataset, on_delete=models.CASCADE, related_name='equipments')
    equipment_name = models.CharField(max_length=255)
    equipment_type = models.CharField(max_length=100)
    flowrate = models.FloatField()
    pressure = models.FloatField()
    temperature = models.FloatField()
    
    class Meta:
        ordering = ['equipment_name']
        
    def __str__(self):
        return f"{self.equipment_name} ({self.equipment_type})"
