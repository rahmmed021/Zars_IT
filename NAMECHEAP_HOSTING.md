# Namecheap Hosting Checklist

## Current Live Domain Status

`http://zarsit.com/` is currently showing a hosting **Account Suspended** page. This is not a Django error and cannot be fixed from project code.

Before the Django site can appear, fix the hosting account/domain status in Namecheap or contact Namecheap support to reactivate the hosting account.

## 1. Upload Project

Upload the full Django project folder to your hosting account. Keep these files in the project root:

- `manage.py`
- `passenger_wsgi.py`
- `.env`
- `requirements.txt`
- `zars_it/`
- `templates/`
- `static/`
- `media/`
- `staticfiles/`

Do not upload your local Windows virtual environment folder:

```text
venv/
```

Namecheap creates its own Linux Python virtual environment in cPanel.

These image folders must be uploaded for the site cards and pages to show correctly:

```text
media/blog/
media/portfolio/
media/services/
media/site/
media/team/
media/testimonials/
```

## 2. Setup Python App

In Namecheap cPanel:

1. Open **Setup Python App**.
2. Create a new application.
3. Choose Python `3.12` if available.
4. Set the application root to the folder containing `manage.py`.
5. Set the application startup file to:

```text
passenger_wsgi.py
```

6. Set the application entry point to:

```text
application
```

## 3. Install Requirements

Run this from the app terminal or SSH inside the virtual environment:

```bash
pip install -r requirements.txt
```

## 4. Environment File

The `.env` file is already prepared for production MySQL hosting.

Before final launch, replace:

```env
ALLOWED_HOSTS=*
```

with your real domain:

```env
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
CSRF_TRUSTED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

## 5. Database

Run migrations:

```bash
python manage.py migrate
```

Load starter site content:

```bash
python load_initial_data.py
```

Create admin user:

```bash
python manage.py createsuperuser
```

## 6. Static Files

Run:

```bash
python manage.py collectstatic --noinput
```

Static files are collected into:

```text
staticfiles/
```

## 7. Restart App

After upload, migration, static collection, or `.env` changes, restart the Python app from Namecheap cPanel.

## Fix MySQL Access Denied

If migration shows an error like:

```text
Access denied for user 'aliflfyi_zarsituser'@'localhost' to database 'aliflfyi_zarsit'
```

then the database user is not assigned to the database, or it does not have privileges.

In Namecheap cPanel:

1. Open **MySQL Databases**.
2. Find **Add User To Database**.
3. Select this user:

```text
aliflfyi_zarsituser
```

4. Select this database:

```text
aliflfyi_zarsit
```

5. Click **Add**.
6. Select **ALL PRIVILEGES**.
7. Click **Make Changes**.

Then rerun:

```bash
python manage.py migrate
python load_initial_data.py
python manage.py collectstatic --noinput
```

Finally restart the Python app.

## Fix Generic Error 500 Page

If the browser only shows Namecheap's generic **Internal Server Error 500** page, check the real Python error from the terminal.

Run these commands from the Python app terminal:

```bash
python manage.py check
python manage.py migrate
python -c "import passenger_wsgi; print(passenger_wsgi.application)"
python manage.py shell -c "from django.db import connection; connection.ensure_connection(); print('DB OK')"
```

If these pass, temporarily set this in `.env`:

```env
DEBUG=True
```

Then restart the Python app and reload the site. Django should show the real error. After fixing it, set:

```env
DEBUG=False
```

Also make sure the live domain is allowed:

```env
ALLOWED_HOSTS=zarsit.com,www.zarsit.com,zarsit.com.alifoundationbd.org,www.zarsit.com.alifoundationbd.org
CSRF_TRUSTED_ORIGINS=http://zarsit.com,http://www.zarsit.com,https://zarsit.com,https://www.zarsit.com,https://zarsit.com.alifoundationbd.org,https://www.zarsit.com.alifoundationbd.org
```

## Fix Broken Uploaded venv

If the traceback contains this path:

```text
/home/aliflfyi/manage.py/venv/Lib/site-packages/
```

then the uploaded Windows `venv` folder is being used on the Linux server. Delete it from the project folder on Namecheap:

```bash
rm -rf /home/aliflfyi/manage.py/venv
```

Then reinstall packages into the cPanel Python app virtual environment:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Upload the latest `passenger_wsgi.py`, then restart the Python app.
