from django.shortcuts import render,redirect,get_object_or_404
from django.views.generic import TemplateView,View
from django.contrib.auth.models import User
from Mediconsult_app.models import *
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse
from django.utils.timezone import now



class indexview(TemplateView):
    template_name = "doctor/index.html"

class adddiseaseview(TemplateView):
    template_name = "doctor/add_disease.html"

    def post(self,request,*args,**kwargs):
        name = request.POST["name"]
        symptoms = request.POST["symptoms"]
        precaution = request.POST["precaution"]
        
        doctor = DoctorSignup.objects.get(user_id=request.user.id)
        disease = Disease_database.objects.create(doctor=doctor,name=name,symptoms=symptoms,precaution=precaution)
        disease.save()
        return HttpResponse(f"<script>alert('Disease Added Successfully');window.location.href='/doctor/add_disease/'</script>")

class viewdiseaseview(TemplateView):
    template_name = "doctor/view_disease.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        doctor= DoctorSignup.objects.get(user_id=self.request.user.id)
        diseases = Disease_database.objects.filter(doctor=doctor.id)
        context['diseases'] = diseases
        return context
    
class removediseaseview(View):
    def dispatch(self,request,*args,**kwargs):
        id = request.GET['id']
        disease = Disease_database.objects.get(id=id)
        disease.delete()
        return redirect('view_disease')
    
class editdiseaseview(TemplateView):
    template_name = "doctor/edit_disease.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        id = self.request.GET['id']
        disease = Disease_database.objects.get(id=id)
        context['disease'] = disease
        return context

    def post(self,request,*args,**kwargs):
        id = request.GET['id']
        name = request.POST["name"]
        symptoms = request.POST["symptoms"]
        precaution = request.POST["precaution"]
        
        disease = Disease_database.objects.get(id=id)
        disease.name = name
        disease.symptoms = symptoms
        disease.precaution = precaution
        disease.save()
        return HttpResponse(f"<script>alert('Disease Updated Successfully');window.location.href='/doctor/view_disease/'</script>")
    


class viewappointmentview(TemplateView):
    template_name = "doctor/view_appointment.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        doctor = DoctorSignup.objects.get(user_id=self.request.user.id)

        today = now().date()  

        appointments = Appointment.objects.filter(
            doctor=doctor,
            date__gte=today        
        ).order_by('date')

        context['Appointments'] = appointments
        return context
    
class acceptappointmentview(View):
    def dispatch(self,request,*args,**kwargs):
        id = request.GET['id']
        app = Appointment.objects.get(id=id)
        app.status = 'accepted'
        app.save() 
        return redirect('view_appointment')
    
class rejectappointmentview(View):
    def dispatch(self,request,*args,**kwargs):
        id = request.GET['id']
        app = Appointment.objects.get(id=id)
        app.status = 'rejected'
        app.save() 
        return redirect('view_appointment')
    
class visitedappointmentview(View):
    def dispatch(self,request,*args,**kwargs):
        id = request.GET['id']
        app = Appointment.objects.get(id=id)
        app.status = 'visited'
        app.save() 
        return redirect('view_appointment')
    
class viewfeedbackview(TemplateView):
    template_name = "doctor/view_feedback.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        doctor= DoctorSignup.objects.get(user_id=self.request.user.id)
        feedbacks = Feedback.objects.filter(appointment__doctor=doctor.id)
        context['Feedback'] = feedbacks
        return context
    
class doctorprofileview(TemplateView):
    template_name = "doctor/profile.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        doctor= DoctorSignup.objects.get(user_id=self.request.user.id)
        context['doctor'] = doctor
        return context
    

class DoctorEditProfileView(View):
    template_name = "doctor/edit_profile.html"

    def get(self, request):
        doctor = DoctorSignup.objects.get(user=request.user)
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

        context = {
            "doctor": doctor,
            "days": days
        }
        return render(request, self.template_name, context)

    def post(self, request):
        doctor = DoctorSignup.objects.get(user=request.user)
        user = request.user

        user.first_name = request.POST.get("fullname")
        user.email = request.POST.get("email")
        user.save()

        doctor.phone_number = request.POST.get("phone")
        doctor.address = request.POST.get("address")
        doctor.specialization = request.POST.get("specialization")
        doctor.available_time = request.POST.get("available_time")
        doctor.total_slots = request.POST.get("slot")
        doctor.consultation_fee = request.POST.get("fee")
        doctor.qualification = request.POST.get("qualification") 

        availability_list = request.POST.getlist("availability")
        doctor.availability = ",".join(availability_list)

        if request.FILES.get("image"):
            doctor.image = request.FILES.get("image")

        doctor.save()

        return redirect("profile")

class Reconsultview(View):
    def dispatch(self, request, *args, **kwargs):
        id = request.GET['id']
        app = Appointment.objects.get(id=id)
        app.status = 'reconsult'
        app.save() 
        return redirect('view_appointment')
    

def reconsult_submit(request):
    if request.method == 'POST':
        appointment_id = request.POST.get('appointment_id')
        date = request.POST.get('date')
        note = request.POST.get('note')
        appointment = Appointment.objects.get(id=appointment_id)
        ReConsultation.objects.create(appointment=appointment,date=date,note=note)
        appointment.status = 'reconsult'
        appointment.save()
        return redirect('view_appointment')


def reconsult_details(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    reconsults = ReConsultation.objects.filter(appointment=appointment)

    return render(request, 'doctor/reconsult_details.html', {
        'appointment': appointment,
        'reconsults': reconsults
    })
