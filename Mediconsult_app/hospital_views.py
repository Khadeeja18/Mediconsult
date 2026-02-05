from django.shortcuts import render,redirect
from django.views.generic import TemplateView,View
from django.contrib.auth.models import User
from Mediconsult_app.models import *
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse


class indexview(TemplateView):
    template_name = "hospital/index.html"

class adddoctorview(TemplateView):
    template_name = "hospital/add_doctor.html"

    def post(self,request,*args,**kwargs):
        full_name = request.POST["fullname"]
        email = request.POST["email"]
        phone_number = request.POST["phone"]
        address = request.POST["address"]
        specialization = request.POST["Specialization"]
        username = request.POST["username"]
        password = request.POST["password"]
        confirm_password = request.POST["confirm_password"]
        image = request.FILES.get("id_proof")
        if password != confirm_password:
            return HttpResponse(f"<script>alert('Password and Confirm Password does not match');window.location.href='/hospital/add_doctor/'</script>")
        elif User.objects.filter(username=username).exists():
            return HttpResponse(f"<script>alert('Username already exists');window.location.href='/hospital/add_doctor/'</script>")
        else:
            user = User.objects.create_user(username=username,password=password,email=email,first_name=full_name,last_name='1')
            user.save()
            hospital = HospitalSignup.objects.get(user_id=request.user.id)
            doctorsignup = DoctorSignup.objects.create(user=user,hospital=hospital,phone_number=phone_number,address=address,specialization=specialization,image=image)
            doctorsignup.save()
            ut = UserType.objects.create(user=user,user_type='doctor')
            ut.save()
            return HttpResponse(f"<script>alert('Doctor Added Successfully');window.location.href='/hospital/add_doctor/'</script>")
        

class viewdoctorview(TemplateView):
    template_name = "hospital/view_doctor.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        hospital= HospitalSignup.objects.get(user_id=self.request.user.id)
        doctors = DoctorSignup.objects.filter(hospital=hospital.id)
        context['doctors'] = doctors
        return context
    
class removedoctorview(View):
    def dispatch(self,request,*args,**kwargs):
        id = request.GET['id']
        doctor = DoctorSignup.objects.get(user_id=id)
        doctor.delete()
        type = UserType.objects.get(user_id=id)
        type.delete()
        user = User.objects.get(id=id)
        user.delete()
        return redirect('view_doctor')
    



class editdoctorview(TemplateView):
    template_name = "hospital/edit_doctor.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        user_id = self.request.GET.get("id")
        doctor = DoctorSignup.objects.get(user_id=user_id)

        # Days list
        days = [
            "Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday", "Sunday"
        ]

        if doctor.availability:
            doctor.availability = doctor.availability.split(",")
        else:
            doctor.availability = []

        context["doctor"] = doctor
        context["days"] = days
        return context

    def post(self, request, *args, **kwargs):
        user_id = request.GET.get("id")

        doctor = DoctorSignup.objects.get(user_id=user_id)
        user = User.objects.get(id=user_id)

        full_name = request.POST.get("fullname")
        email = request.POST.get("email")
        phone_number = request.POST.get("phone")
        address = request.POST.get("address")
        specialization = request.POST.get("specialization")
        available_time = request.POST.get("available_time")
        availability = request.POST.getlist("availability")
        slot=request.POST.get("slot")
        fee=request.POST.get("fee")
        image = request.FILES.get("image")
        user.first_name = full_name
        user.email = email
        user.save()
        doctor.phone_number = phone_number
        doctor.address = address
        doctor.specialization = specialization
        doctor.availability = ",".join(availability)
        doctor.available_time = available_time
        doctor.total_slots = slot
        doctor.consultation_fee = fee
        if image:
            doctor.image = image
        doctor.save()
        return HttpResponse("<script>""alert('Doctor Details Updated Successfully');""window.location.href='/hospital/';""</script>")
    
from django.views.generic import TemplateView
from .models import HospitalSignup, DoctorSignup, Appointment

class viewhsptlappointmentview(TemplateView):
    template_name = "hospital/view_hsptl_appointment.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        hospital = HospitalSignup.objects.filter(
            user=self.request.user
        ).first()

        if not hospital:
            context['Appointments'] = Appointment.objects.none()
            context['doctors'] = DoctorSignup.objects.none()
            context['selected_doctor'] = None
            return context

        doctors = DoctorSignup.objects.filter(hospital=hospital)

        selected_doctor = self.request.GET.get('doctor_id')

        appointments = Appointment.objects.filter(
            doctor__hospital=hospital
        ).select_related('doctor')

        if selected_doctor:
            appointments = appointments.filter(doctor_id=selected_doctor)

        context['Appointments'] = appointments
        context['doctors'] = doctors
        context['selected_doctor'] = selected_doctor

        return context
    
class hospitalprofileview(TemplateView):
    template_name = "hospital/profile.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        hospital = HospitalSignup.objects.get(user_id=self.request.user.id)
        context['hospital'] = hospital
        return context
    
