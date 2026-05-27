from django.shortcuts import render,redirect,get_list_or_404
from .models import Register
from .forms import LoginForm
from .forms import FirstLoginForm
import random
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.hashers import check_password,make_password  
from .forms import SetPasswordForm 
from .models import Course
from .models import Enrollment
from .forms import ChangePasswordForm
from django.contrib.auth.models import User

# Create your views here.
from django.http import HttpResponse

def home(request):
    return render(request,'base.html')

def about(request):
    return render(request,'about.html')

def contact(request):
    return render(request,'contact.html')

def courses(request):
    return render(request,'course.html')

from django.shortcuts import render, redirect

def register(request):
    
    course_list=Course.objects.all()

    if request.method == "POST":
        
        name = request.POST.get("reg_full_name")
        dob = request.POST.get("reg_dob")
        gender = request.POST.get("reg_gender")
        education = request.POST.get("reg_qualification")
        mobile = request.POST.get("reg_mobile")
        email = request.POST.get("reg_email")
        guardian_name = request.POST.get("reg_guardian_name")
        guardian_occ = request.POST.get("reg_guardian_occupation")
        guardian_mobile = request.POST.get("reg_guardian_mobile")
        
        course_id = request.POST.get("reg_course")
        
        if not course_id:
            messages.error(request,"please select a course")
            return redirect("register")
        
        course_obj=Course.objects.get(id=course_id)
        
        training = request.POST.get("reg_training")
        location = request.POST.get("reg_training_location")

        # checkbox → multiple values
        timing_list = request.POST.getlist("reg_preferred_timings")
        timing = ", ".join(timing_list)
        
        address = request.POST.get("reg_address")
        country = request.POST.get("reg_country")
        state = request.POST.get("reg_state")
        city = request.POST.get("reg_city")
        pincode = request.POST.get("reg_zip")
        profile_pic=request.FILES.get("profile_pic")
        
        if Register.objects.filter(email=email).exists():
            messages.error(request,"Email already registered")
            return redirect("register")

        Register.objects.create(
            name=name,
            dob=dob,
            gender=gender,
            education=education,
            mobile=mobile,
            email=email,
            guardian_name=guardian_name,
            guardian_occ=guardian_occ,
            guardian_mobile=guardian_mobile,
            courses=course_obj,
            training=training,
            location=location,
            timing=timing,
            address=address,
            country=country,
            state=state,
            city=city,
            pincode=pincode,
            profile_pic=profile_pic
        )
        
        send_mail(
            subject="Registration",
            message=f"Hi {name} ,Your registration is completed successfully.",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[email],
            fail_silently=False
        )

        return redirect("login")

    return render(request, "register.html",{"courses":course_list})

def login_view(request):
    if request.method=="POST":
        form=LoginForm(request.POST)

        if form.is_valid():
            email=form.cleaned_data['email']
            password=form.cleaned_data['password']
            
            try:
                user_obj=Register.objects.get(email=email)
                                            
                if not user_obj.password:
                    messages.error(request,"please complete first time login")
                    return redirect('firstlogin')
                
                if check_password(password,user_obj.password):
                    request.session["email"]=user_obj.email
                    return redirect("dashboard")
                else:
                    messages.error(request,"Invalid password")
                
            except Register.DoesNotExist:
                messages.error(request,"User not found")
                
    else:
        form=LoginForm()
    return render(request,'login.html',{'form':form})

def first_login(request):
    if request.method=="POST":
        form=FirstLoginForm(request.POST)
        if form.is_valid():
            email=form.cleaned_data['email']
            
            try:
                user=Register.objects.get(email=email)
                
            except Register.DoesNotExist:
                messages.error(request,"Email not Registered")
                return redirect("firstlogin") 
             
            otp=random.randint(1000,9999)
            
            request.session['otp']=otp
            request.session['email']=email
            
            try:
                send_mail(
                    subject="OTP Verification",
                    message=f'Your OTP is {otp}.',
                    from_email=settings.EMAIL_HOST_USER,
                    recipient_list=[email],
                    fail_silently=False
                )
                messages.success(request,"OTP sent successfully")
                return redirect("verify_otp")
                
            except Exception as e:
                messages.error(request,"Failed to send OTP")
    else:
        form=FirstLoginForm()
            
    return render(request,"firstlogin.html",{'form':form})

def verify_otp(request):
    if request.method=="POST":
        mail_id=request.POST.get('email')
        entered_otp=request.POST.get('otp')
        
        session_email=request.session.get('email')
        session_otp=request.session.get('otp')
        
        if mail_id==session_email and str(entered_otp)==str(session_otp):
            messages.success(request,"OTP Verified")
            return redirect('set_password')
        else:
            messages.error(request,"Invalid email or OTP")
    return render(request,'otp_verify.html') 


def set_password(request):
    email=request.session.get("email")
    
    if not email:
        return redirect("login")
    
    if request.method=="POST":
        print(request.POST)
        form=SetPasswordForm(request.POST)
        
        if form.is_valid():            
            password=form.cleaned_data["password"]
            
            user=Register.objects.get(email=email)
            user.password=make_password(password)
            user.is_first_login = False
            user.save()
                    
            request.session.pop("otp", None)                
            request.session["email"]=user.email
                    
            messages.success(request, "Password set successfully")
            return redirect("login")
        
        else:
            return render(request,"login_password.html",{"form":form})
            
    else:
        form=SetPasswordForm()
    return render(request,"login_password.html",{"form":form})
        
        
def dashboard(request):
    email=request.session.get("email")
    
    if not email:
        return redirect("login")
    
    user=Register.objects.get(email=email)
    
    enrollments=Enrollment.objects.filter(user=user)
    
    courses=Course.objects.all()
    
    return render(request,"dashboard.html",{"user_data":user,"courses":courses,"enrollments":enrollments})
    
    # return render(request,'dashboard.html')

def edit_profile(request):
    email = request.session.get("email")

    if not email:
        return redirect("login")

    # user = Register.objects.filter(email=email).first()
    try:
        user = Register.objects.get(email=email)
    except Register.DoesNotExist:
        return redirect("login")

    if request.method == "POST":
        user.name = request.POST.get("name")
        user.mobile = request.POST.get("mobile")
        new_email = request.POST.get("email")
        if new_email:
            user.email=new_email
            request.session["email"]=new_email
        user.city = request.POST.get("reg_city")
        user.dob=request.POST.get("dob")
        user.gender=request.POST.get("reg_gender")
        user.education=request.POST.get("reg_qualification")
        user.training=request.POST.get("reg_training")
        user.location=request.POST.get("reg_training_location")
        timing_list = request.POST.getlist("reg_preferred_timings")
        user.timing = ", ".join(timing_list)
        user.address=request.POST.get("reg_address")
        user.country=request.POST.get("reg_country")
        user.state=request.POST.get("reg_state")
        user.pincode=request.POST.get("reg_zip")
        course_id=request.POST.get("reg_course")
        if course_id:
            user.courses=Course.objects.get(id=course_id)
        
        if request.FILES.get("profile_pic"):
            user.profile_pic=request.FILES.get("profile_pic")
        
        user.save()

        messages.success(request, "Profile updated successfully")
        return redirect("dashboard")

    return render(request, "dashboard.html", {"user_data": user})

def logout_view(request):
    return redirect('login')

def courses_view(request):
    courses=Course.objects.all()
    print(courses)
    return render (request,"courses.html",{"courses":courses})

def enroll_course(request,course_id):
    if request.method=="POST":
        email=request.session.get("email")
        
        if not email:
            return redirect("login")
        
        user=Register.objects.get(email=email)
        course=Course.objects.get(id=course_id)
        
        Enrollment.objects.get_or_create(user=user,course=course)
        
        return redirect("dashboard")
         
def profile_view(request):
    email=request.session.get("email")
    
    if not email:
        return redirect("login")
    
    user=Register.objects.get(email=email)
    
    enrollments=Enrollment.objects.filter(user=user)
    
    return render(request,"profile.html",{"enrollments":enrollments}) 

def change_password(request):
    if request.method == "POST":
        email=request.session.get("email")
        
        if not email:
            return redirect("login")
        
        user = Register.objects.get(email=email)
        
        old = request.POST.get("old_password")
        new = request.POST.get("new_password")
        confirm = request.POST.get("confirm_password")

        if not check_password(old,user.password):
            messages.error(request,"Old password incorrect")
        elif new != confirm:
            messages.error(request,"Passwords do not match")
        else:
            user.password=make_password(new)
            user.save()
            messages.success(request,"Password updated successfully")

    return redirect("dashboard")
    
def placement(request):
    return render(request,'placement.html')

def faq(request):
    return render(request,'faq.html')

def review(request):
    return render(request,'review.html')


