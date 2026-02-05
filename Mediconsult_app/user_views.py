from django.shortcuts import render,redirect
from django.views.generic import TemplateView,View
from django.contrib.auth.models import User
from Mediconsult_app.models import *
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.views.generic import TemplateView
from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from datetime import date, datetime
from .models import DoctorSignup, Appointment, UserSignup
from django.db.models import Q
from django.utils.timezone import now
from django.views.decorators.http import require_POST


class indexview(TemplateView):
    template_name = "user/index.html"

class ViewHospitals(TemplateView):
    template_name = "user/user_view_hospitals.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        query = self.request.GET.get('q') 

        hospitals = HospitalSignup.objects.filter(user__last_name='1')

        if query:
            hospitals = hospitals.filter(
                Q(user__first_name__icontains=query) |
                Q(location__icontains=query)            
            )

        context['hospitals'] = hospitals
        context['query'] = query

        return context


class view_doctor(TemplateView):
    template_name = "user/user_view_doctors.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        hospital_id = self.kwargs['hospital_id']
        hospital = get_object_or_404(HospitalSignup, id=hospital_id)

        query = self.request.GET.get('q')  # search text

        doctors = DoctorSignup.objects.filter(hospital=hospital)

        if query:
            doctors = doctors.filter(
                Q(user__first_name__icontains=query) |
                Q(specialization__icontains=query)
            )

        context['hospital'] = hospital
        context['doctors'] = doctors
        context['query'] = query

        return context

    
class single_doctor(TemplateView):
    template_name = "user/single_doctor.html"

    def get_context_data(self,**kwargs):
        context=super().get_context_data(**kwargs)
        id = self.request.GET['id']
        doctors=DoctorSignup.objects.filter(id=id)
        context['doctors']=doctors
        return context
    





def parse_date_safe(date_str):
    try:
        return date.fromisoformat(date_str)  # YYYY-MM-DD
    except (ValueError, TypeError):
        try:
            return datetime.strptime(date_str, "%b. %d, %Y").date()
        except (ValueError, TypeError):
            return date.today()


class appointmentview(TemplateView):
    template_name = "user/appointment.html"

    # -------------------- GET --------------------
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        doctor = get_object_or_404(
            DoctorSignup, id=self.request.GET.get("id")
        )

        user_signup = UserSignup.objects.get(user=self.request.user)

        selected_date = parse_date_safe(self.request.GET.get("date"))

        # Block past dates
        if selected_date < date.today():
            selected_date = date.today()

        # Slot calculation
        booked_count = Appointment.objects.filter(
            doctor=doctor,
            date=selected_date
        ).count()

        remaining_slots = doctor.total_slots - booked_count

        context.update({
            "doctor": doctor,
            "user": user_signup,
            "selected_date": selected_date,
            "remaining_slots": remaining_slots,
            "today": date.today(),
            "availability": doctor.availability,
        })

        return context

    # -------------------- POST --------------------
    def post(self, request, *args, **kwargs):

        doctor = get_object_or_404(
            DoctorSignup, id=request.POST.get("doctor_id")
        )

        user = UserSignup.objects.get(user=request.user)

        appointment_date = parse_date_safe(request.POST.get("date"))

        if appointment_date < date.today():
            return HttpResponse(
                "<script>alert('Past dates are not allowed');history.back();</script>"
            )

        if Appointment.objects.filter(
            doctor=doctor,
            user=user,
            date=appointment_date
        ).exists():
            return HttpResponse(
                "<script>alert('You already booked this doctor on this date');history.back();</script>"
            )

        available_days = doctor.availability.split(",") if doctor.availability else []
        selected_day_name = appointment_date.strftime("%A")

        if selected_day_name not in available_days:
            return HttpResponse(
                "<script>alert('Doctor is not available on this day');history.back();</script>"
            )

        booked_count = Appointment.objects.filter(
            doctor=doctor,
            date=appointment_date
        ).count()

        if booked_count >= doctor.total_slots:
            return HttpResponse(
                "<script>alert('No slots available for selected date');history.back();</script>"
            )

        slot_number = booked_count + 1

        Appointment.objects.create(
            doctor=doctor,
            user=user,
            name=request.POST.get("fullname"),
            email=request.POST.get("email"),
            phone_number=request.POST.get("phone"),
            address=request.POST.get("address"),
            date=appointment_date,
            slot_number=slot_number, 
        )

        return HttpResponse(
            f"<script>alert('Appointment booked successfully! "
            f"Your slot number is {slot_number}');"
            "window.location.href='/user/';</script>"
        )
    




class view_appointment_user(TemplateView):
    template_name = "user/my_appointments.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        user_signup = UserSignup.objects.get(user=self.request.user)

        appointments = Appointment.objects.filter(
            user=user_signup
        ).order_by('-created_at')

        context['Appointments'] = appointments
        return context
    
class feedbackview(TemplateView):
    template_name = "user/feedback.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user_signup = UserSignup.objects.get(user=self.request.user)
        feed=Feedback.objects.filter(user=user_signup)
        appointment_id = self.request.GET.get('id')
        context['appointment_id'] = appointment_id
        context['feedback'] = feed
        return context
    
    def post(self,request):
        user_signup=UserSignup.objects.get(user=request.user)
        appointment_id = request.POST['appointment_id']
        title =request.POST['title']
        feedback_text=request.POST['feedback']
        Feedback.objects.create(user=user_signup,title=title,feedback_text=feedback_text,appointment_id=appointment_id)
        return HttpResponse(f"<script>alert('Feedback submitted successfully');window.location.href='/user/'</script>")
    
class complaintview(TemplateView):
    template_name = "user/complaint.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user_signup = UserSignup.objects.get(user=self.request.user)
        complaints=Complaint.objects.filter(user=user_signup)
        context['complaint'] = complaints
        return context
    
    def post(self,request):
        user_signup=UserSignup.objects.get(user=request.user)
        subject =request.POST['subject']
        complaint_text=request.POST['complaint']
        Complaint.objects.create(user=user_signup,subject=subject,complaint=complaint_text)
        return HttpResponse(f"<script>alert('Complaint submitted successfully');window.location.href='/user/complaint/'</script>")
    
class userprofileview(TemplateView):
    template_name = "user/profile.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user_signup = UserSignup.objects.get(user=self.request.user)
        context['user'] = user_signup
        return context



def user_reconsult_details(request, appointment_id):
    user_signup = get_object_or_404(UserSignup, user=request.user)

    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        user=user_signup
    )

    reconsult = get_object_or_404(
        ReConsultation,
        appointment=appointment
    )

    return render(
        request,
        "user/reconsult_details.html",
        {
            "appointment": appointment,
            "reconsult": reconsult
        }
    )

def upload_reconsult_response(request):
    reconsult_id = request.POST.get("reconsult_id")
    note = request.POST.get("note")
    document = request.FILES.get("document")

    reconsult = get_object_or_404(ReConsultation, id=reconsult_id)

    if reconsult.appointment.user.user != request.user:
        return redirect("user_view_appointments")

    if note:
        reconsult.note_from_user = note

    if document:
        reconsult.document_from_user = document

    reconsult.save()

    return redirect(
        "user_reconsult_details",
        appointment_id=reconsult.appointment.id
    )
