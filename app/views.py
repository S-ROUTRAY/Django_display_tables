from django.shortcuts import render


# Create your views here.
from app.models import *

def display_Emp(request):
    QSLEO=Emp.objects.all()
    QSLEO=Emp.objects.all().order_by('empname')
    QSLEO=Emp.objects.all().order_by('-empname')#descending order
    QSLEO=Emp.objects.filter(job='SALESMAN')
    QSLEO=Emp.objects.exclude(job='SALESMAN')
    d={'QSLEO':QSLEO}
    return render(request,'display_Emp.html',d)

def display_Dept(request):
    QSLDO=Dept.objects.all()
    d={'QSLDO':QSLDO}
    return render(request,'display_Dept.html',d)

def display_Salgrade(request):
    QSLSGO=Salgrade.objects.all()
    d={'QSLSGO':QSLSGO}
    return render(request,'display_Salgrade.html',d)


