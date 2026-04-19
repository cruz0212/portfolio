# PythonAnywhere Deployment

This project is prepared for PythonAnywhere deployment.

## 1. Upload the project

Upload this folder to PythonAnywhere, for example into:

`/home/yourusername/DJANGO_PRAC`

You can use GitHub, `git clone`, or the PythonAnywhere file upload tools.

## 2. Create a virtualenv

PythonAnywhere's current `innit` system image supports Python 3.12 and 3.13.

```bash
mkvirtualenv --python=/usr/bin/python3.13 portfolio-env
workon portfolio-env
cd ~/DJANGO_PRAC
pip install -r requirements.txt
```

## 3. Create the web app

In the PythonAnywhere `Web` tab:

1. Create a new web app.
2. Choose `Manual configuration`.
3. Choose the same Python version as your virtualenv, for example `Python 3.13`.
4. Set the virtualenv to:

```text
/home/yourusername/.virtualenvs/portfolio-env
```

5. Set both `Source code` and `Working directory` to:

```text
/home/yourusername/DJANGO_PRAC
```

## 4. Set environment variables

In the PythonAnywhere `Web` tab, add these environment variables:

```text
DJANGO_DEBUG=False
DJANGO_SECRET_KEY=replace-this-with-a-new-secret-key
DJANGO_ALLOWED_HOSTS=yourusername.pythonanywhere.com
DJANGO_CSRF_TRUSTED_ORIGINS=https://yourusername.pythonanywhere.com
```

If you use a custom domain later, add it to both host-related variables.

## 5. Edit the WSGI file

Open the WSGI file linked in the `Web` tab and replace the Django section with:

```python
import os
import sys

path = "/home/yourusername/DJANGO_PRAC"
if path not in sys.path:
    sys.path.insert(0, path)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()
```

## 6. Run Django commands in a Bash console

```bash
workon portfolio-env
cd ~/DJANGO_PRAC
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py check
```

## 7. Configure static files

In the PythonAnywhere `Web` tab, add this static mapping:

```text
URL: /static/
Directory: /home/yourusername/DJANGO_PRAC/staticfiles
```

## 8. Reload the site

Click `Reload` in the `Web` tab, then visit:

```text
https://yourusername.pythonanywhere.com/
```

## Official references

- Deploying an existing Django project on PythonAnywhere:
  https://help.pythonanywhere.com/pages/DeployExistingDjangoProject/
- Static files in Django on PythonAnywhere:
  https://help.pythonanywhere.com/pages/DjangoStaticFiles/
- Supported Python versions:
  https://help.pythonanywhere.com/pages/PythonVersions/
