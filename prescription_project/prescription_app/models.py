from django.db import models

# Create your models here.

class Prescription(models.Model):
    patient_name = models.CharField(max_length=100)
    age = models.IntegerField(null=True, blank=True)
    blood_group = models.CharField(max_length=5, blank=True, null=True)
    # 👨‍⚕️ Healthcare context
    doctor = models.CharField(max_length=100, blank=True, null=True)
    hospital = models.CharField(max_length=150, blank=True, null=True)

    # 💊 Medication details
    medicines = models.TextField()
    period = models.CharField(max_length=50, blank=True, null=True)

    # 🏭 Supply chain
    supplier = models.CharField(max_length=100, blank=True, null=True)

    # 📝 Extra info
    notes = models.TextField(blank=True)

    # ⏱ Metadata
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.patient_name