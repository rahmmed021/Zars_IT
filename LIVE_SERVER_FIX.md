# Zars IT Live Server Fix

## 1. Fix Account Suspended First

The live URL currently shows a hosting **Account Suspended** page:

```text
http://zarsit.com/
```

This is controlled by Namecheap/cPanel, not Django. Contact Namecheap or reactivate the hosting account before testing the site again.

## 2. Upload Correct Project Files

Upload the project root that contains:

```text
manage.py
passenger_wsgi.py
.env
requirements.txt
zars_it/
blog/
contact/
core/
media_gallery/
portfolio/
services/
templates/
static/
staticfiles/
media/
```

Do not upload:

```text
venv/
__pycache__/
smoke.sqlite3
staticfiles/
```

Generate `staticfiles/` on the server with `collectstatic` instead of uploading it from Windows.

## 3. Upload Image Folders

Make sure these folders are present on the server:

```text
media/blog/
media/portfolio/
media/services/
media/site/
media/team/
media/testimonials/
```

The blog and portfolio thumbnails are already in:

```text
media/blog/
media/portfolio/
```

## 4. cPanel Python App Settings

In **Setup Python App**:

```text
Application root: folder containing manage.py
Startup file: passenger_wsgi.py
Entry point: application
Python version: 3.12 if available
```

Restart the app after saving.

## 5. Install Packages

Open the Python app terminal and run:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## 6. Database Privileges

In **cPanel > MySQL Databases**, add user to database:

```text
User: aliflfyi_zarsituser
Database: aliflfyi_zarsit
Privileges: ALL PRIVILEGES
```

## 7. Confirm `.env`

Use:

```env
DEBUG=False
ALLOWED_HOSTS=zarsit.com,www.zarsit.com,zarsit.com.alifoundationbd.org,www.zarsit.com.alifoundationbd.org
DATABASE_URL=
DB_NAME=aliflfyi_zarsit
DB_USER=aliflfyi_zarsituser
DB_HOST=localhost
DB_PORT=3306
CSRF_TRUSTED_ORIGINS=http://zarsit.com,http://www.zarsit.com,https://zarsit.com,https://www.zarsit.com,https://zarsit.com.alifoundationbd.org,https://www.zarsit.com.alifoundationbd.org
STATIC_ROOT=/home/aliflfyi/public_html/static
MEDIA_ROOT=/home/aliflfyi/public_html/media
```

Keep your existing `DB_PASSWORD` value.

## 8. Run Django Commands

Run:

```bash
python manage.py check
python manage.py migrate
python load_initial_data.py
python manage.py collectstatic --noinput
```

If `collectstatic` fails with a permission error like:

```text
Permission denied: '/home/aliflfyi/manage.py/staticfiles/admin/img'
```

delete the existing `staticfiles` folder and recreate it with your cPanel user:

```bash
rm -rf staticfiles
mkdir staticfiles
chmod 755 staticfiles
python manage.py collectstatic --noinput
```

If `rm -rf staticfiles` is blocked, delete the `staticfiles` folder from cPanel File Manager, then run:

```bash
mkdir staticfiles
chmod 755 staticfiles
python manage.py collectstatic --noinput
```

Then test:

```bash
python -c "import passenger_wsgi; print(passenger_wsgi.application)"
python manage.py shell -c "from django.db import connection; connection.ensure_connection(); print('DB OK')"
```

## 9. Restart and Test

Restart the Python app from cPanel.

Then visit:

```text
http://zarsit.com/
http://zarsit.com/blog/
http://zarsit.com/portfolio/
```

If images do not show, confirm the `media/` folder was uploaded and file permissions are readable.

## 10. Fix Missing Design or Images

If the HTML loads but CSS/images do not, put static and media files in the public web root:

```bash
mkdir -p /home/aliflfyi/public_html/static
mkdir -p /home/aliflfyi/public_html/media
chmod 755 /home/aliflfyi/public_html/static
chmod 755 /home/aliflfyi/public_html/media
python manage.py collectstatic --noinput
cp -R media/* /home/aliflfyi/public_html/media/
find /home/aliflfyi/public_html/static -type d -exec chmod 755 {} \;
find /home/aliflfyi/public_html/static -type f -exec chmod 644 {} \;
find /home/aliflfyi/public_html/media -type d -exec chmod 755 {} \;
find /home/aliflfyi/public_html/media -type f -exec chmod 644 {} \;
```

Then test these URLs directly:

```text
http://zarsit.com/static/css/style.css
http://zarsit.com/media/site/hero_bg.png
http://zarsit.com/media/blog/tax_planning_startups.png
```

## 11. Safari Live Browser Fix

If the site works in one browser but not Safari:

1. First confirm the hosting account is active. If `zarsit.com` shows **Account Suspended**, this must be fixed in Namecheap before Django can run.
2. Clear Safari cache or test in a Private Window.
3. Make sure SSL is installed and active in cPanel.
4. Test both:

```text
https://zarsit.com/
http://zarsit.com/
```

5. Make sure `.env` includes:

```env
ALLOWED_HOSTS=zarsit.com,www.zarsit.com,zarsit.com.alifoundationbd.org,www.zarsit.com.alifoundationbd.org
CSRF_TRUSTED_ORIGINS=http://zarsit.com,http://www.zarsit.com,https://zarsit.com,https://www.zarsit.com,https://zarsit.com.alifoundationbd.org,https://www.zarsit.com.alifoundationbd.org
USE_X_FORWARDED_HOST=True
SECURE_PROXY_SSL_HEADER=True
```

6. If SSL is fully active and HTTPS works, you may enable secure cookies:

```env
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
```

Then restart the Python app.
