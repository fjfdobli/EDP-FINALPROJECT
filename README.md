# Student records

A Django web app to add, list, filter, edit and delete student records.

## What it does

- List all students with full name, course, gender and age.
- Add a student with first name, last name, course (BS-CS, BS-DS, BS-IT or BS-IS), gender and age.
- Edit a student using the same form.
- Delete a student after a confirmation prompt.
- Filter the list by name, gender, course and an age range.

## Built with

- Python and Django 5.2 (the project was generated with Django 5.0)
- SQLite
- HTML templates styled with Tailwind CSS from a CDN

## How to run it locally

1. Install Python 3.
2. Install the dependencies from `requirements.txt`:

   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

   On macOS or Linux, activate with `source venv/bin/activate`.
3. From the repository root, set up the database and start the server:

   ```
   python manage.py migrate
   python manage.py runserver
   ```

4. Open http://127.0.0.1:8000/.

The database is SQLite. `python manage.py migrate` creates `db.sqlite3` at the repository root, and git ignores it.

Run the tests with `python manage.py test`.

## Settings from the environment

The settings read these environment variables, so nothing secret or machine-specific lives in the code:

| Variable | Default | Use |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | A local-only placeholder | Any long random string. Set it anywhere other than your own machine. |
| `DJANGO_DEBUG` | `true` | Set to `false` to turn off debug pages outside local development. |
| `DJANGO_ALLOWED_HOSTS` | empty (only localhost works while debug is on) | Comma-separated host names the site answers to, such as `example.com,www.example.com`. Needed when `DJANGO_DEBUG` is `false`. |

## Project structure

- `manage.py`: Django command line entry point
- `requirements.txt`: Python dependencies
- `FINALPROJECT/`: settings and root URLs
- `Students/`: the student app
  - `models.py`: the `Student` model
  - `forms.py`: the student form
  - `views.py`, `urls.py`: list, add, edit and delete
  - `templates/students/`: `list.html` and `add.html`
  - `migrations/`: database migration

## School project

Built as a group project for a final project, by:

- Dobli, Ferdinand John
- Lanaja, Chris Lawrence
- Quianzon, Edward Anthony
