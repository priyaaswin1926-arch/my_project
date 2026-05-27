from django.urls import path
from . import views

urlpatterns=[
    path('',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    path('register/',views.register,name='register'),
    path('login/', views.login_view, name='login'),
    path('firstlogin/',views.first_login,name='firstlogin'),
    path('verify/',views.verify_otp,name="verify_otp"),
    path('setpassword/',views.set_password,name="set_password"),
    path('dashboard/',views.dashboard,name="dashboard"),
    path('edit-profile/',views.edit_profile,name='edit_profile'),
    path('logout/',views.logout_view,name="logout"),
    
    path('courses/',views.courses_view,name='courses'),
    path('enroll/<int:course_id>/',views.enroll_course,name='enroll_course'),
    path('profile/',views.profile_view,name='profile'),
    path('change-password/',views.change_password,name='change_password'),
    
    path('placement/',views.placement,name='placement'),
    path('faq/',views.faq,name='faq'),
    path('review/',views.review,name='review'),
]