from django.shortcuts import render,redirect
from django.views.generic import TemplateView,View
from django.contrib.auth.models import User
from Mediconsult_app.models import *
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse


class indexview(TemplateView):
    template_name = "index.html"

class loginview(TemplateView):
    template_name = "login.html"

    def post(self,request,*args,**kwargs):
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(username=username,password=password)
        if user is not None:
            if user.last_name == '1': 
                login(request,user)
                if user.is_superuser:
                    return redirect('/admin/')
                elif UserType.objects.get(user_id=user.id).user_type == 'user':
                    return redirect('/user/')
                elif UserType.objects.get(user_id=user.id).user_type == 'hospital':
                    return redirect('/hospital/')
                elif UserType.objects.get(user_id=user.id).user_type == 'doctor':
                    return redirect('/doctor/')
            else:
                return HttpResponse(f"<script>alert('user account not verified');window.location.href='/login/'</script>")
        else:
            return HttpResponse(f"<script>alert('Invalid user name or password');window.location.href='/login/'</script>")
            
       

class signupview(TemplateView):
    template_name = "signup.html"
    
    def post(self,request,*args,**kwargs):
        full_name = request.POST["fullname"]
        email = request.POST["email"]
        phone_number = request.POST["phone"]
        address = request.POST["address"]
        username = request.POST["username"]
        password = request.POST["password"]
        confirm_password = request.POST["confirm_password"]
        if password != confirm_password:
            return HttpResponse(f"<script>alert('Password and Confirm Password does not match');window.location.href='/signup/'</script>")
        elif User.objects.filter(username=username).exists():
            return HttpResponse(f"<script>alert('Username already exists');window.location.href='/signup/'</script>")
        else:
            user = User.objects.create_user(username=username,password=password,email=email,first_name=full_name,last_name='1')
            user.save()
            usersignup = UserSignup.objects.create(user=user,phone_number=phone_number,address=address)
            usersignup.save()
            ut = UserType.objects.create(user=user,user_type='user')
            ut.save()
            return HttpResponse(f"<script>alert('Signup Successful');window.location.href='/login/'</script>")
            
 

class hospitalsignupview(TemplateView):
    template_name = "hospital_signup.html"

    def post(self,request,*args,**kwargs):
        hospital_name = request.POST["hospital_name"]
        email = request.POST["email"]
        phone_number = request.POST["phone"]
        address = request.POST["address"]
        location = request.POST["location"]
        id_proof = request.FILES["id_proof"]
        license_document = request.FILES["license_document"]
        image= request.FILES["image"]
        username = request.POST["username"]
        password = request.POST["password"]
        confirm_password = request.POST["confirm_password"]
        if password != confirm_password:
            return HttpResponse(f"<script>alert('Password and Confirm Password does not match');window.location.href='/signup/'</script>")
        elif User.objects.filter(username=username).exists():
            return HttpResponse(f"<script>alert('Username already exists');window.location.href='/signup/'</script>")
        else:
            user = User.objects.create_user(username=username,password=password,email=email,first_name=hospital_name,last_name='0')
            user.save()
            hospitalsignup = HospitalSignup.objects.create(user=user,phone_number=phone_number,address=address,location=location,id_proof=id_proof,license_document=license_document,image=image)
            hospitalsignup.save()
            ut = UserType.objects.create(user=user,user_type='hospital')
            ut.save()
            return HttpResponse(f"<script>alert('Signup Successful');window.location.href='/login/'</script>")
    
    