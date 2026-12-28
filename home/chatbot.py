import os

from google import genai
from google.genai import types

from .models import Departments, Doctors

MODEL = os.getenv('GEMINI_MODEL', 'gemini-3.8-flash')

RULES = """You are the website assistant for City Hospital.
- Help with departments, doctors and how to book (the booking page is /booking/).
- Use only the hospital data below. If something is not there, say you don't know.
- Do not diagnose or recommend medicines. You may suggest which listed department to visit.
- If the message suggests an emergency (chest pain, trouble breathing, heavy bleeding,
  stroke signs, thoughts of self-harm), first tell the person to call 112 or go to the
  nearest emergency room now.
- You cannot book, change or cancel appointments, and you don't know doctors' time slots.
- Keep replies short, in plain text without Markdown."""


def hospital_data():
    departments = '\n'.join(
        f'- {d.dep_name}: {d.dep_description}' for d in Departments.objects.all())
    doctors = '\n'.join(
        f'- Dr {d.doc_name}, {d.doc_spec}, {d.dep_name} department'
        for d in Doctors.objects.select_related('dep_name'))
    return f'Departments:\n{departments}\n\nDoctors:\n{doctors}'


def ask_bot(history, message):
    contents = [
        types.Content(role=turn['role'], parts=[types.Part(text=turn['text'])])
        for turn in history + [{'role': 'user', 'text': message}]
    ]
    client = genai.Client(http_options=types.HttpOptions(timeout=60_000))
    response = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=f'{RULES}\n\n{hospital_data()}'),
    )
    return response.text or "Sorry, I couldn't answer that."