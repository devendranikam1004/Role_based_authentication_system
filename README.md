# Smart Role-Based Authentication in Django

A complete Django project with a custom user model, role-aware dashboards, profile fields, admin-only user management, authentication views, validation, templates, styling, and tests.

## Roles

- Admin
- Manager
- Staff
- Customer

## Included User Fields

- username
- email
- first name
- last name
- role
- phone number
- department
- employee ID
- address
- date of birth
- profile photo
- verification status

## Run Locally

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.
