# Zars IT Django Website

A full-stack Django website for Zars IT with admin-managed content, MySQL-ready settings, media uploads, SEO fields, contact forms, quote requests, services, blog, portfolio, testimonials, team, pricing, FAQs, and a reusable media gallery.

## Project Structure

```text
zars_it/              Django project settings and root URLs
core/                 Site settings, team, testimonials, pricing, FAQs, SEO
services/             Services and service features
blog/                 Blog categories and posts
portfolio/            Projects and project galleries
contact/              Contact and quote request forms
media_gallery/        Admin-managed website image gallery
templates/            Django templates
static/               CSS, JavaScript, static images
media/                Uploaded and placeholder media files
load_initial_data.py  Starter content loader
```

## MySQL Setup

Create the database and user in MySQL:

```sql
CREATE DATABASE zars_it_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'zars_user'@'localhost' IDENTIFIED BY 'zars_password';
GRANT ALL PRIVILEGES ON zars_it_db.* TO 'zars_user'@'localhost';
FLUSH PRIVILEGES;
```

Copy `.env.example` to `.env`, then update credentials:

```env
DEBUG=True
SECRET_KEY=change-this-secret-key
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=mysql://zars_user:zars_password@127.0.0.1:3306/zars_it_db
```

The project uses `django-environ` and PyMySQL as the MySQL driver.

## Local Setup

```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python load_initial_data.py
python manage.py createsuperuser
python manage.py runserver
```

Open:

- Website: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin/`

## Admin CMS Areas

From Django admin, the site owner can manage:

- Company information, logo, favicon, hero, about image, footer, social links
- Contact page map title, Google Maps embed URL, and public map link
- Services, service features, icons, banners, pricing, order, active status
- Blog categories and posts with SEO fields
- Portfolio projects and gallery images
- Media gallery images by website section
- Testimonials, team members, pricing packages, FAQs, SEO settings
- Contact messages and quote requests

## Media and Static Files

Uploaded files are stored in `media/` during development. Static assets are served from `static/`; for production, run:

```powershell
python manage.py collectstatic
```

Configure your production web server to serve `STATIC_ROOT` and `MEDIA_ROOT`.

## Seed Data

Run this after migrations to create starter content and placeholder image references:

```powershell
python load_initial_data.py
```

The admin can replace all placeholder images through Django admin.
