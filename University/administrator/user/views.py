import smtplib

from django.shortcuts import render, redirect
from django.urls import reverse

from user.models import userlogin, student, course, department, faculty, enrollment, exam, payment, grades, newuser




# Create your views here.


def insertuserlogin(request):
    if request.method=="POST":
        username=request.POST.get('t1')
        password = request.POST.get('t2')
        userlogin.objects.create(username=username,password=password)
        return render(request, 'login.html')
    return render(request, 'login.html')


def logcheck(request):
    if request.method=="POST":
        username=request.POST.get('t1')
        password = request.POST.get('t2')
        count=userlogin.objects.filter(username=username).count()
        if count>=1:
            udata=userlogin.objects.get(username=username)
            request.session['username'] = username
            upass=udata.password
            utype=udata.utype
            if upass==password:
                if utype=='admin':
                    return render(request,'administrator_home.html')
                if utype=='user':
                    return render(request,'user_home.html')


        else:
            return render(request,'userlogin.html',{'msg':'invalid password'})
    else:
        return render(request, 'userlogin.html', {'msg': 'invalid username'})

    return render(request,'userlogin.html')

def insernewuser(request):
    return render(request,'newuser.html')

def insertstudent(request):
    if request.method == 'POST':
        s1 = request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        s7 = request.POST.get("t7")
        s8 = request.POST.get("t8")
        s9 = request.POST.get("t9")
        s10 = request.POST.get("t10")
        student.objects.create(studentid=s1,firstname=s2,lastname=s3,dateofbirth=s4,gender=s5,email=s6,phonenumber=s7,address=s8,enrollmentdate=s9,courseid=s10)
        s1 = student.objects.all().order_by('id').last()
        s1 = int(s1.studentid) + 1
        return render(request, 'students.html',{'s1':s1})
    s1 = student.objects.all().order_by('id').last()
    s1 = int(s1.studentid) + 1
    return render(request,'students.html',{'s1':s1})

def showstudentdetail(request):
    userdict=student.objects.all()
    return render(request,"showstudents.html",{"userdict":userdict})


def studentdel(request,pk):
    id=student.objects.get(id=pk)
    id.delete()
    userdict = student.objects.all()
    return render(request, "showstudents.html", {"userdict": userdict})




def insertdepartment(request):
    if request.method == 'POST':
        s1 = request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        department.objects.create(departmentid=s1,departmentname=s2,departmenthead=s3,contactinfo=s4)
        return render(request, 'department.html')
    return render(request,'department.html')



def showstdepatmentdetail(request):
    userdict=department.objects.all()
    return render(request,"showdepartmentdetail.html",{"userdict":userdict})

def deptdel(request,pk):
    id=department.objects.get(id=pk)
    id.delete()
    userdict = department.objects.all()
    return render(request, "showdepartmentdetail.html", {"userdict": userdict})





def insertcourse(request):
    if request.method == 'POST':
        s1 = request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        course.objects.create(courseid=s1,coursename=s2,coursedescription=s3,departmentid=s4,credits=s5,semester=s6)
        return render(request, 'course.html')
    return render(request,'course.html')


def showscoursedetail(request):
    userdict=course.objects.all()
    return render(request,"showcoursedetail.html",{"userdict":userdict})

def coursedel(request,pk):
    id=course.objects.get(id=pk)
    id.delete()
    userdict = course.objects.all()
    return render(request, "showcoursedetail.html", {"userdict": userdict})






def insertfaculty(request):
    if request.method == 'POST':
        s1 = request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        s7 = request.POST.get("t7")
        s8 = request.POST.get("t8")
        faculty.objects.create(facultyid=s1,firstname=s2,lastname=s3,email=s4,phonenumber=s5,department=s6,position=s7,salary=s8)
        s1 = faculty.objects.all().order_by('facultyid').last()
        s1 = int(s1.facultyid) + 1
        return render(request, 'faculty.html')
    s1 = faculty.objects.all().order_by('facultyid').last()
    s1 = int(s1.facultyid) + 1
    return render(request,'faculty.html')



def showfacultydetail(request):
    userdict=faculty.objects.all()
    return render(request,"showfacultydetail.html",{"userdict":userdict})


def facultydel(request,pk):
    id=faculty.objects.get(id=pk)
    id.delete()
    userdict = faculty.objects.all()
    return render(request, "showfacultydetail.html", {"userdict": userdict})



def insertenrollment(request):
    if request.method == 'POST':
        s1 = request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        enrollment.objects.create(enrollmentid=s1,studentid=s2,courseid=s3,enrollmentdate=s4)
        s1 = enrollment.objects.all().order_by('enrollmentid').last()
        s1 = int(s1.enrollmentid) + 1
        return render(request, 'enrollment.html',{'s1':s1})
    s1 = enrollment.objects.all().order_by('enrollmentid').last()
    s1 = int(s1.enrollmentid) + 1
    return render(request,'enrollment.html',{'s1':s1})




def showenrollmentdetail(request):
    userdict=enrollment.objects.all()
    return render(request,"showenrollmentdetail.html",{"userdict":userdict})

def enrolldel(request,pk):
    id=enrollment.objects.get(id=pk)
    id.delete()
    userdict = enrollment.objects.all()
    return render(request, "showenrollmentdetail.html", {"userdict": userdict})








def insertexam(request):
    if request.method == 'POST':
        s1 = request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        s6 = request.POST.get("t6")
        s7 = request.POST.get("t7")
        exam.objects.create(examid=s1,courseid=s2,examdate=s3,department=s4,examtype=s5,subject=s6,duration=s7)

        return render(request, 'exam.html')

    return render(request,'exam.html')



def showexamdetail(request):
    userdict=exam.objects.all()
    return render(request,"showexamdetail.html",{"userdict":userdict})


def examldel(request,pk):
    id=exam.objects.get(id=pk)
    id.delete()
    userdict = exam.objects.all()
    return render(request, "showexamdetail.html", {"userdict": userdict})



def insertgrade(request):
    if request.method == 'POST':
        s1 = request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        grades.objects.create(gradeid=s1,studentid=s2,courseid=s3,examid=s4,grade=s5)
        s1 = grades.objects.all().order_by('gradeid').last()
        s1 = int(s1.gradeid) + 1
        return render(request, 'grade.html')
    s1 = grades.objects.all().order_by('gradeid').last()
    s1 = int(s1.gradeid) + 1
    return render(request,'grade.html')




def showgradedetail(request):
    userdict=grades.objects.all()
    return render(request,"showgradedetail.html",{"userdict":userdict})


def gradedel(request,pk):
    id=grades.objects.get(id=pk)
    id.delete()
    userdict = grades.objects.all()
    return render(request, "showgradedetail.html", {"userdict": userdict})




def insertpayment(request):
    if request.method == 'POST':
        s1 = request.POST.get("t1")
        s2 = request.POST.get("t2")
        s3 = request.POST.get("t3")
        s4 = request.POST.get("t4")
        s5 = request.POST.get("t5")
        payment.objects.create(paymentid=s1,studentid=s2,paymentdate=s3,amount=s4,paymenttype=s5)
        s1 = payment.objects.all().order_by('paymentid').last()
        s1 = int(s1.paymentid) + 1
        return render(request, 'payment.html', {'s1':s1})
    s1 = payment.objects.all().order_by('paymentid').last()
    s1 = int(s1.paymentid) + 1
    return render(request,'payment.html',{'s1':s1})

def showpaymentdetail(request):
    userdict=payment.objects.all()
    return render(request,"showpaymentdetail.html",{"userdict":userdict})


def paymentdel(request,pk):
    id=payment.objects.get(id=pk)
    id.delete()
    userdict = payment.objects.all()
    return render(request, "showpaymentdetail.html", {"userdict": userdict})







def forgotpassword(request):
    if request.method == "POST":
        uname = request.POST.get('t1', '').strip()
        try:
            userlog = userlogin.objects.get(username=uname)
            upass = userlog.password
            try:
                mail = smtplib.SMTP('smtp.gmail.com', 587)
                mail.ehlo()
                mail.starttls()
                mail.login('fauxy.drago@gmail.com', 'jssw zxju mqpf bfae')
                subject = "Your University  Password"
                body = f"Hello,\n\nYour password is: {upass}\n\nThank you,\nUniversity Management Team"
                message = f"Subject: {subject}\nTo: {uname}\nFrom: fauxy.drago@gmail.com\n\n{body}"
                mail.sendmail('fauxy.drago@gmail.com', uname, message)
                mail.quit()
                return render(request, 'forgot.html', {'msg': 'Your password has been sent to your email', 'success': True})
            except Exception as e:
                return render(request, 'forgot.html', {'msg': f'Email sending failed: {str(e)}'})
        except userlogin.DoesNotExist:
            return render(request, 'forgot.html', {'msg': 'No account found with this email. Please register first.'})
    return render(request, 'forgot.html')






def insertnewuser(request):
    if request.method=="POST":
        s1=request.POST.get("t1")
        mailid = request.POST.get("t2")
        mobileno = request.POST.get("t3")
        city= request.POST.get("t4")
        password=request.POST.get("t5")
        msg="your password is "+password+""
        newuser.objects.create(username=s1,emailid=mailid,mobileno=mobileno,city=city)
        userlogin.objects.create(username=mailid,password=password,utype='user')

        mail = smtplib.SMTP('smtp.gmail.com', 587)
        mail.ehlo()
        mail.starttls()
        mail.login('fauxy.drago@gmail.com', 'jssw zxju mqpf bfae')
        subject = "Your University  Password"
        body = f"Hello,\nYour user name is :{s1} \nYour password is: {password}\nThank you,\nUniversity Management Team"
        msg = f"Subject: {subject}\nTo: {s1}\nFrom: fauxy.drago@gmail.com\n\n{body}"
        mail.sendmail('fauxy.drago@gmail.com',mailid , msg)
        mail.close()
        return render(request, "newuser.html")
    return render(request,"newuser.html")

def changepassword(request):
    uname=request.session['username']
    if request.method == 'POST':
        currentpass = request.POST.get('t1', '')
        newpass = request.POST.get('t2', '')
        confirmpass = request.POST.get('t3', '')
        email=request.POST.get('t4', '')

        ucheck = userlogin.objects.filter(username=uname).values()
        for a in ucheck:
            u = a['username']
            p = a['password']
            if u == uname and currentpass == p:
                if newpass == confirmpass:
                    userlogin.objects.filter(username=uname).update(password=newpass)
                    base_url=reverse('logcheck')
                    msg='password has been changed successfully'

                    mail = smtplib.SMTP('smtp.gmail.com', 587)
                    mail.ehlo()
                    mail.starttls()
                    mail.login('fauxy.drago@gmail.com', 'jssw zxju mqpf bfae')
                    subject = " University Management System"
                    body = f"Hello,\nYour user name is :{u} \nYour current password is: {p}\nThank you,\nUniversity Management Team"
                    msg = f"Subject: {subject}\nTo: {u}\nFrom: fauxy.drago@gmail.com\n\n{body}"
                    mail.sendmail('fauxy.drago@gmail.com', email, msg)
                    mail.close()
                    return redirect(base_url,msg=msg)
                else:
                    return render(request, 'logcheck.html',{'msg': 'both the usename and password are incorrect'})
            else:
                return render(request, 'changepassword.html',{'msg': 'invalid username'})

    return render(request, 'changepassword.html')





def showindex(request):
    return render(request,"index.html")


