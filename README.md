# Freelancer Housewife Portal - Setup Instructions

## Overview
A Django-based web application that allows housewives to find and apply for freelance jobs, with admin functionality for job management.

## Features
- User registration and authentication system
- Custom user profiles for housewives
- Job posting and application system
- Admin dashboard for managing jobs and applications
- Search and filter functionality for jobs
- Responsive Bootstrap UI
- Integrated chatbot assistant
- Secure password storage

## Project Structure
```
Project_Final/
├── manage.py
├── requirements.txt
├── freelancer_portal/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── accounts/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   └── migrations/
├── jobs/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   └── migrations/
├── templates/
│   ├── base.html
│   ├── accounts/
│   │   ├── register.html
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── profile.html
│   │   ├── change_password.html
│   │   └── logout.html
│   └── jobs/
│       ├── job_list.html
│       ├── job_detail.html
│       ├── job_form.html
│       ├── apply_job.html
│       └── job_confirm_delete.html
├── static/
│   ├── css/
│   │   ├── style.css
│   │   └── chatbot.css
│   ├── js/
│   │   └── script.js
│   └── img/
└── media/
```

## Database Schema

### Users Table (accounts_user)
- id (Primary Key)
- username (Unique)
- email (Unique)
- first_name
- last_name
- user_type (choices: housewife, admin)
- phone
- address (Text)
- skills (Text)
- experience (Text)
- profile_picture (Image)
- password (Hashed)
- is_active
- is_staff
- is_superuser
- created_at
- updated_at

### Jobs Table (jobs_job)
- id (Primary Key)
- title
- description (Text)
- requirements (Text)
- budget (Decimal)
- location
- category
- posted_by (Foreign Key to User)
- status (choices: open, closed)
- created_at
- updated_at

### Applications Table (jobs_application)
- id (Primary Key)
- job (Foreign Key to Job)
- applicant (Foreign Key to User)
- cover_letter (Text)
- proposed_rate (Decimal)
- status (choices: pending, accepted, rejected)
- created_at
- updated_at

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Create Database Migrations
```bash
python manage.py makemigrations accounts
python manage.py makemigrations jobs
python manage.py makemigrations
```

### Step 3: Apply Migrations
```bash
python manage.py migrate
```

### Step 4: Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```
- Enter username, email, and password when prompted
- This will be your admin account for accessing Django admin panel

### Step 5: Collect Static Files
```bash
python manage.py collectstatic
```
- Type 'yes' when prompted to confirm

### Step 6: Run Development Server
```bash
python manage.py runserver
```
- The application will be available at: http://127.0.0.1:8000/

## Accessing the Application

### For Housewife Users:
1. Navigate to http://127.0.0.1:8000/
2. Click "Register" to create a new account
3. Fill in your profile information including skills and experience
4. Browse available jobs and apply
5. Post your own jobs if needed

### For Admin Users:
1. Navigate to http://127.0.0.1:8000/admin/
2. Login with superuser credentials
3. Manage users, jobs, and applications
4. View dashboard at http://127.0.0.1:8000/accounts/dashboard/

## Features Walkthrough

### Housewife Dashboard:
- View posted jobs
- Track applications
- Browse available jobs
- Manage profile

### Admin Dashboard:
- View statistics (users, jobs, applications)
- Manage job postings
- Review and approve/reject applications
- User management

### Job Management:
- Create, edit, delete job postings
- Search and filter jobs
- Apply for jobs with cover letter and proposed rate
- View application status

### Profile Management:
- Update personal information
- Add skills and experience
- Upload profile picture
- Change password

## Testing the Application

### Create Test Data:
1. Register as a housewife user
2. Post a few sample jobs
3. Apply for jobs as another user
4. Login as admin to review applications

### Test Scenarios:
- User registration and login
- Job posting and editing
- Job application process
- Admin approval workflow
- Search functionality
- Profile management

## Security Features
- Password hashing using Django's built-in authentication
- CSRF protection on all forms
- User permission checks
- Secure file upload handling
- SQL injection protection through Django ORM

## Deployment Notes

### For Production:
1. Change DEBUG = False in settings.py
2. Update ALLOWED_HOSTS in settings.py
3. Set up a production database (PostgreSQL recommended)
4. Configure static files serving
5. Set up SSL certificate
6. Use environment variables for sensitive settings

### Example Production Settings:
```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']
SECRET_KEY = 'your-secure-secret-key'
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'freelancer_portal',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## Common Issues & Solutions

### Issue: Static files not loading
- Solution: Run `python manage.py collectstatic` and ensure DEBUG=False is not set during development

### Issue: Database migration errors
- Solution: Delete db.sqlite3 and re-run migrations with `python manage.py makemigrations` and `python manage.py migrate`

### Issue: Admin panel not accessible
- Solution: Ensure you have created a superuser with `python manage.py createsuperuser`

## Support
For any issues or questions, refer to Django documentation or contact the development team.

## License
This project is for educational purposes and internship submission.