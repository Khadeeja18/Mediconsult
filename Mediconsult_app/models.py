from django.db import models
from django.contrib.auth.models import User

class UserType(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=50, null=True)  

class UserSignup(models.Model):
   user = models.ForeignKey(User, on_delete=models.CASCADE)
   phone_number = models.CharField(max_length=10, null=True)
   address = models.TextField(null=True)
   image= models.FileField(upload_to='user_images/', null=True)

class HospitalSignup(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=10, null=True)
    address = models.TextField(null=True)
    location = models.CharField(max_length=100, null=True)
    id_proof = models.FileField(upload_to='hospital_id_proofs/', null=True)
    license_document = models.FileField(upload_to='hospital_license_documents/', null=True)
    image = models.FileField(upload_to='hospital_images/', null=True)

class DoctorSignup(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    hospital = models.ForeignKey(HospitalSignup, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=10, null=True)
    address = models.TextField(null=True)
    specialization = models.CharField(max_length=100, null=True)
    image = models.FileField(upload_to='doctor_images/', null=True)
    availability = models.CharField(max_length=255, null=True, blank=True)
    available_time = models.CharField(max_length=100, null=True)
    qualification = models.CharField(max_length=255, null=True)
    total_slots = models.IntegerField(default=0)
    consultation_fee = models.IntegerField(null=True)

class Disease_database(models.Model):
    doctor = models.ForeignKey(DoctorSignup, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    symptoms = models.TextField()
    precaution = models.TextField()

class Appointment(models.Model):
    doctor = models.ForeignKey(DoctorSignup, on_delete=models.CASCADE)
    user = models.ForeignKey(UserSignup, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    email = models.EmailField()
    phone_number = models.CharField(max_length=10)
    address = models.TextField()
    date = models.DateField()
    status = models.CharField(max_length=20, default='booked')
    slot_number = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Feedback(models.Model):
    user = models.ForeignKey(UserSignup, on_delete=models.CASCADE)
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=100 , null=True)
    feedback_text = models.TextField(null=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)

class Complaint(models.Model):
    user = models.ForeignKey(UserSignup, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100 , null=True)
    complaint = models.TextField(null=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)


class ReConsultation(models.Model):
    appointment = models.ForeignKey(Appointment,on_delete=models.CASCADE)
    date = models.DateField()
    note = models.TextField()
    document_from_user = models.FileField( upload_to='reconsult_docs/', null=True, blank=True)
    note_from_user = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

