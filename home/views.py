from django.shortcuts import render
from django.http import HttpResponse
from .models import Departments, Doctors, Booking

# Create your views here.
def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def booking(request):
    return render(request, 'booking.html')

def doctors(request):
    dict_docs = {
        'docs': Doctors.objects.all()
        }
    return render(request, 'doctors.html', dict_docs)

def department(request):
    dict_depts = {
        'dept': Departments.objects.all()
        }
    return render(request, 'department.html', dict_depts)

def contact(request):
    return render(request, 'contact.html')

