# Hospital-Booking-System
A web-based hospital appointment booking application developed using Python and Django. It helps patients view hospital departments and doctors and submit appointment requests online.
Features
- View hospital information and departments.
- Browse doctors and their specializations.
- Book an appointment by entering patient details and selecting a doctor.
- View booking confirmation.
- Manage doctors, departments, and bookings through Django Admin.
Technologies Used
- Python
- Django
- SQLite
- HTML, CSS and JavaScript
- Bootstrap
- Pillow
Getting Started
1. Clone the repository
git clone https://github.com/MuhammedSafvanK/Hospital-Booking-System.git
cd Hospital-Booking-System
2. Create and activate a virtual environment
python -m venv venv
Windows:
venv\Scripts\activate
macOS / Linux:
source venv/bin/activate
3. Install dependencies
pip install Django django-crispy-forms crispy-bootstrap4 Pillow
4. Apply migrations
python manage.py migrate
5. Create an admin account
python manage.py createsuperuser
6. Start the server
python manage.py runserver
Open http://127.0.0.1:8000/ in your browser.
Admin Panel
Visit http://127.0.0.1:8000/admin/ and log in with your superuser account to manage doctors, departments, and appointments.
Project Structure
Hospital-Booking-System/
├── django_project/   # Django project settings and URLs
├── home/             # Models, views, forms and application URLs
├── templates/        # HTML templates
├── static/           # CSS, JavaScript and images
├── uploads/          # Uploaded doctor images
├── manage.py
└── README.md
Future Improvements
- Patient registration and login
- Doctor availability and time-slot selection
- Appointment cancellation and status tracking
- Email or SMS notifications
Author
Muhammed Safvan K

GitHub: MuhammedSafvanK
If you find this project useful, consider giving the repository a ⭐.
