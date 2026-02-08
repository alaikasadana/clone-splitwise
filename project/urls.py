"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app.views import *
from app import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", home, name="home"),
    path("login/",login,name="login"),
    path("signup/",signup,name="signup"),
    path('logout/', views.logout, name='logout'),
    path('logout1/',views.logout1,name='logout1'),
 

    path('adminpanel/', views.adminpanel, name='adminpanel'),
    path('add-department/', views.add_department, name='add_department'),
    path('add-employee/', views.add_employee, name='add_employee'),

    path('all-departments/', views.all_departments, name='all_department'),
    path('all-employees/', views.all_employees, name='all_employee'),

    path('remove-employee/<int:id>/', views.remove_employee, name='remove_employee'),
    path('remove-department/<int:id>/', views.remove_department, name='remove_department'),

    path('forget',views.forget,name='forget'),
    path("forgot_password",views.forgot_password,name='forgot_password'),
    path("newpassword",views.newpassword,name='newpassword'),
    path("otp",views.otp,name='otp'),
    path("newpass",views.newpass,name='newpass'),
    path("confirm",views.confirm,name='confirm'),
    path('resend_otp',views.resend_otp,name="resend_otp"),


    path('emppanel',views.emppanel,name='emppanel'),
    path("apply_query",views.apply_query,name='apply_query'),
    path("submit_query",views.submit_query,name="submit_query"),
    path("profile",views.profile,name="profile"),
    path("show_query",views.show_query,name="show_query"),
    path("a_reply/<int:pk>/",views.a_reply,name="a_reply"),
    path("reply_query/<int:pk>/",views.reply_query,name="reply_query"),
    path("pending_query",views.pending_query,name="pending_query"),
    path("done_query",views.done_query,name="done_query"),
    path("Edit/<int:pk>/",views.Edit,name="Edit"),
    path("Edit_query/<int:pk>/",views.Edit_query,name="Edit_query"),
    path("search/",views.search,name="search"),
    path('delete/<int:pk>/', views.Del, name='Del'),
     path('all_quries',views.all_quries,name='all_quries'),


]
