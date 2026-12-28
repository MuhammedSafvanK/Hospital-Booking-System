from django.shortcuts import render
from django.http import HttpResponse
from .models import Departments, Doctors, Booking
from .forms import BookingForm
# Create your views here.
def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'confirmation.html')
    else:
        form = BookingForm()
        dict_form = {
            'form': form
        }
        return render(request, 'booking.html', dict_form)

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

