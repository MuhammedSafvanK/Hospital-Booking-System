from django.shortcuts import render
from django.http import HttpResponse
from .models import Departments, Doctors, Booking
from .forms import BookingForm

import json
import logging

from django.core.cache import cache
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .chatbot import ask_bot

logger = logging.getLogger(__name__)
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

@require_POST
def chat(request):
    try:
        message = str(json.loads(request.body)['message']).strip()
    except (ValueError, KeyError, TypeError):
        return JsonResponse({'reply': 'Invalid request.'}, status=400)
    if not message or len(message) > 500:
        return JsonResponse({'reply': 'Please send 1 to 500 characters.'}, status=400)

    # simple limit: 10 messages per minute per IP
    key = f"chat:{request.META.get('REMOTE_ADDR')}"
    cache.add(key, 0, 60)
    if cache.incr(key) > 10:
        return JsonResponse({'reply': 'Too many messages. Please wait a minute.'}, status=429)

    history = request.session.get('chat_history', [])
    try:
        reply = ask_bot(history, message)
    except Exception:
        logger.exception('Chatbot request failed')
        return JsonResponse(
            {'reply': 'The assistant is unavailable. In an emergency call 112.'}, status=503)

    history += [{'role': 'user', 'text': message}, {'role': 'model', 'text': reply}]
    request.session['chat_history'] = history[-10:]
    return JsonResponse({'reply': reply})
