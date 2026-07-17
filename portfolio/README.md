# Muthumari A Portfolio

A Flask portfolio site with a responsive user interface, contact form, and Vercel configuration.

## Local development

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python app.py
```

## Environment variables

Set `SECRET_KEY` in deployed environments. Set `DATABASE_URL` to a managed PostgreSQL database for persistent contacts and analytics. Without it, Vercel uses temporary `/tmp` SQLite storage. Optional email settings: `MAIL_SERVER`, `MAIL_PORT`, `MAIL_USERNAME`, `MAIL_PASSWORD`, and `MAIL_DEFAULT_SENDER`.
