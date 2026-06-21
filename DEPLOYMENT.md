# Deployment Notes

## Python Version

Use Python `3.12.13`.

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a production `.env` file based on `.env.example`.

Minimum required values:

```env
DEBUG=False
SECRET_KEY=replace-with-a-secure-secret
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=
DB_NAME=database_name
DB_USER=database_user
DB_PASSWORD=database_password
DB_HOST=localhost
DB_PORT=3306
```

## Database Setup

```bash
python manage.py migrate
python load_initial_data.py
```

## Static Files

```bash
python manage.py collectstatic --noinput
```

The collected static files are written to:

```text
staticfiles/
```

## Passenger/cPanel

Use this file as the Passenger WSGI entry:

```text
passenger_wsgi.py
```

The callable is:

```python
application
```

Restart the app from cPanel after changing `.env`, Python packages, or project files.

## Admin

Create an admin user after deployment:

```bash
python manage.py createsuperuser
```
