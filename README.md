# PhLogin - Django Login Project

A Django-based login application with multiple authentication pages.

## Features

- User authentication system
- Multiple login pages (Google, Instagram, GitHub)
- User registration and sign-in functionality
- Activity tracking
- Responsive web design

## Requirements

- Python 3.x
- Django 6.0+

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd phlogin
```

2. Install dependencies:
```bash
pip install django
```

3. Run migrations:
```bash
python manage.py migrate
```

4. Create a superuser (optional):
```bash
python manage.py createsuperuser
```

5. Run the development server:
```bash
python manage.py runserver
```

## Project Structure

- `login/` - Main application directory
- `phlogin/` - Django project settings
- `templates/` - HTML templates
- `static/` - Static files (CSS, JS, images)

## Settings

The project uses SQLite as the default database. For production, update the database settings in `phlogin/settings.py`.

## License

[Add your license here]

