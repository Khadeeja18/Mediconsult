from django.shortcuts import render,redirect
from django.views.generic import TemplateView,View
from django.contrib.auth.models import User
from Mediconsult_app.models import *
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse


class indexview(TemplateView):
    template_name = "admin/index.html"

class verifyhospitalview(TemplateView):
    template_name = "admin/verify_hospital.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        hospitals = HospitalSignup.objects.filter(user__last_name='0')
        approved_hsptl = HospitalSignup.objects.filter(user__last_name='1')
        rejected_hsptl = HospitalSignup.objects.filter(user__last_name='2')
        context['hospitals'] = hospitals
        context['approved_hsptl'] = approved_hsptl
        context['rejected_hsptl'] = rejected_hsptl
        return context
    
class approve_hospitalview(View):
    def dispatch(self,request,*args,**kwargs):
        id = request.GET['id']
        user = User.objects.get(id=id)
        user.last_name = '1'
        user.save()
        return redirect('verify_hospital')
    
class reject_hospitalview(View):
    def dispatch(self,request,*args,**kwargs):
        id = request.GET['id']
        user = User.objects.get(id=id)
        user.last_name = '2'
        user.save()
        return redirect('verify_hospital')
    

class viewdoctorview(TemplateView):
    template_name = "admin/view_doctor.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        hospital_id = self.request.GET.get('hospital')

        if hospital_id:
            doctors = DoctorSignup.objects.filter(hospital_id=hospital_id)
        else:
            doctors = DoctorSignup.objects.all()

        context['doctors'] = doctors
        context['hospitals'] = HospitalSignup.objects.filter(user__last_name='1')
        return context
    
class viewuserview(TemplateView):
    template_name = "admin/view_user.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        users = UserSignup.objects.all()
        context['users'] = users
        return context
    
class viewdiseaseview(TemplateView):
    template_name = "admin/admin_view_disease.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        diseases = Disease_database.objects.all()
        context['diseases'] = diseases
        return context
    
class viewcomplaintview(TemplateView):
    template_name = "admin/view_complaint.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        complaints = Complaint.objects.all()
        context['complaints'] = complaints
        return context
    