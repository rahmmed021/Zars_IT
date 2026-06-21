# Zars IT Project

## Overview

Zars IT is a Django website with CMS-managed services, blog posts, portfolio projects, contact forms, media uploads, SEO fields, and admin controls.

## Main Files

- `manage.py` - Django command runner
- `zars_it/settings.py` - Django settings
- `zars_it/urls.py` - root URL routing
- `passenger_wsgi.py` - Passenger/cPanel WSGI entry file
- `requirements.txt` - Python package dependencies
- `load_initial_data.py` - seed data for site content

## Local Run

```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python load_initial_data.py
python manage.py runserver
```

Open:

- Website: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin/`

## Static Files

```powershell
python manage.py collectstatic --noinput
```

Static output directory:

```text
staticfiles/
```

## Deployment Entry

Passenger should load:

```text
passenger_wsgi.py
```

The WSGI callable is:

```python
application
```
