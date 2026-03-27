from django.db import models


# Create your models here.


class userlogin(models.Model):
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    utype = models.CharField(max_length=20,default='user')


class student(models.Model):
    studentid = models.CharField(max_length=20)
    firstname = models.CharField(max_length=30)
    lastname = models.CharField(max_length=30)
    dateofbirth = models.CharField(max_length=20)
    gender = models.CharField(max_length=20)
    email = models.CharField(max_length=30)
    phonenumber = models.CharField(max_length=20)
    address = models.CharField(max_length=100)
    enrollmentdate = models.CharField(max_length=20)
    courseid = models.CharField(max_length=20)


class department(models.Model):
    departmentid = models.CharField(max_length=30)
    departmentname = models.CharField(max_length=30)
    departmenthead = models.CharField(max_length=30)
    contactinfo = models.CharField(max_length=20)


class course(models.Model):
    courseid = models.CharField(max_length=20)
    coursename = models.CharField(max_length=40)
    coursedescription = models.CharField(max_length=60)
    departmentid = models.CharField(max_length=20)
    credits = models.CharField(max_length=30)
    semester = models.CharField(max_length=20)


class faculty(models.Model):
    facultyid = models.CharField(max_length=20)
    firstname = models.CharField(max_length=30)
    lastname = models.CharField(max_length=30)
    email = models.CharField(max_length=30)
    phonenumber = models.CharField(max_length=20)
    department = models.CharField(max_length=20)
    position = models.CharField(max_length=20)
    salary = models.CharField(max_length=20)


class enrollment(models.Model):
    enrollmentid = models.CharField(max_length=20)
    studentid = models.CharField(max_length=20)
    courseid = models.CharField(max_length=20)
    enrollmentdate = models.CharField(max_length=20)


class exam(models.Model):
    examid = models.CharField(max_length=20)
    courseid = models.CharField(max_length=20)
    examdate = models.CharField(max_length=20)
    department = models.CharField(max_length=20)
    examtype = models.CharField(max_length=20)
    subject = models.CharField(max_length=20)
    duration = models.CharField(max_length=20)


class grades(models.Model):
    gradeid = models.CharField(max_length=20)
    studentid = models.CharField(max_length=20)
    courseid = models.CharField(max_length=20)
    examid = models.CharField(max_length=20)
    grade = models.CharField(max_length=20)


class payment(models.Model):
    paymentid = models.CharField(max_length=20)
    studentid = models.CharField(max_length=20)
    paymentdate = models.CharField(max_length=20)
    amount = models.CharField(max_length=20)
    paymenttype = models.CharField(max_length=20)

class newuser(models.Model):
    username = models.CharField(max_length=20)
    emailid= models.CharField(max_length=30, )
    mobileno = models.CharField(max_length=30)
    city= models.CharField(max_length=35)
