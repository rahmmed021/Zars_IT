# Offline Local Run

Use this when you want to run the project locally without the live Namecheap MySQL database.

## Windows PowerShell

From the project folder:

```powershell
.\run_offline.ps1
```

Open:

```text
http://127.0.0.1:8000/
```

Admin:

```text
http://127.0.0.1:8000/admin/
```

## Manual Commands

```powershell
$env:DEBUG="True"
$env:SECRET_KEY="django-insecure-zars-it-local-offline-key"
$env:ALLOWED_HOSTS="localhost,127.0.0.1"
$env:DATABASE_URL="sqlite:///offline.sqlite3"
$env:STATIC_ROOT="staticfiles"
$env:MEDIA_ROOT="media"
python manage.py migrate
python load_initial_data.py
python manage.py runserver 127.0.0.1:8000
```

## Notes

- `.env` is for live hosting.
- `.env.offline` is for local offline use.
- The local database is `offline.sqlite3`.
- The existing `media/` images are used locally.
