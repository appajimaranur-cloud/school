"""
URL configuration for administrator project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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

from user import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('insertuserlogin',views.insertuserlogin,name='insertuserlogin'),
    path('insernewuser',views.insernewuser,name='insernewuser'),
    path('insertstudent',views.insertstudent,name='insertstudent'),
    path('insertdepartment',views.insertdepartment,name='insertdepartment'),
    path('insertcourse',views.insertcourse,name='insertcourse'),
    path('insertfaculty',views.insertfaculty,name='insertfaculty'),
    path('insertenrollment',views.insertenrollment,name='insertenrollment'),
    path('insertexam',views.insertexam,name='insertexam'),
    path('insertgrade',views.insertgrade,name='insertgrade'),
    path('insertpayment',views.insertpayment,name='insertpayment'),
    path('showstudentdetail', views.showstudentdetail, name='showstudentdetail'),
    path('showstdepatmentdetail',views.showstdepatmentdetail,name='showstdepatmentdetail'),
    path('showscoursedetail',views.showscoursedetail,name='showscoursedetail'),
    path('showfacultydetail',views.showfacultydetail,name='showfacultydetail'),
    path('showenrollmentdetail',views.showenrollmentdetail,name='showenrollmentdetail'),
    path('showexamdetail',views.showexamdetail,name='showexamdetail'),
    path('showgradedetail',views.showgradedetail,name='showgradedetail'),
    path('showpaymentdetail',views.showpaymentdetail,name='showpaymentdetail'),
    path('studentdel/<int:pk>',views.studentdel,name='studentdel'),
    path('deptdel/<int:pk>',views.deptdel,name='deptdel'),
    path('coursedel/<int:pk>',views.coursedel,name='coursedel'),
    path('enrolldel/<int:pk>',views.enrolldel,name='enrolldel'),
    path('examldel/<int:pk>',views.examldel,name='examldel'),
    path('facultydel/<int:pk>',views.facultydel,name='facultydel'),
    path('gradedel/<int:pk>',views.gradedel,name='gradedel'),
    path('paymentdel/<int:pk>',views.paymentdel,name='paymentdel'),
    path('logcheck',views.logcheck,name='logcheck'),
    path('changepassword',views.changepassword,name='changepassword'),
    path('',views.showindex,name='showindex'),
    path('forgotpassword',views.forgotpassword,name='forgotpassword'),
    path('insertnewuser',views.insertnewuser,name='insertnewuser'),

]
