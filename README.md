# Easy Time Curtains & Blinds Backend

## Render deployment

Install dependencies with `pip install -r requirements.txt`. In the Render web
service settings, use this start command:

```sh
gunicorn myproject.wsgi:application --workers 1
```

The Django project package is `myproject`. In the Render service's Environment
settings, configure these values for production (`DEBUG=False`):

- `SECRET_KEY`: a unique, random value of at least 50 characters. Keep it secret
  and stable across deployments. Do not use the placeholder in `.env.example`.
- `ALLOWED_HOSTS`: the API hostname only, without `https://`.
- `STOREFRONT_ORIGINS` and `SITE_URL`: the storefront's HTTPS origin.
- `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT`: the production
  MySQL connection details. `127.0.0.1` points to the Render instance itself.

The remaining optional settings are listed in `.env.example`. Do not commit
production secrets to the repository.

The app temporarily uses Django's local memory cache. Rate limit counters are
per process and reset on restart. Use one Gunicorn worker and one service
instance while using this cache. Configure a shared cache before scaling.
