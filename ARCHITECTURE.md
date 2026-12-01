# CyberLord architecture

## Target structure

The repository is being migrated in phases:

```text
app.py                 Compatibility entry point and route coordinator
cyberlord_ai.py        Offline knowledge base
artificial_brain.py    Shared AI orchestration
super_mode.py          Document and YouTube helpers
monitor_worker.py      One-shot or persistent monitoring process
kali-worker/           Restricted low-intensity scanner
static/css/            Organized design tokens, components, and page CSS
static/js/             Focused browser modules
templates/             Jinja views
migrations/            Database migration procedures
tests/                 Standalone and planned pytest coverage
```

## Migration rules

1. Keep public URLs stable while moving implementation behind blueprints.
2. Put SQLAlchemy models in a models package.
3. Put provider/business integrations in services.
4. Keep Flask route functions limited to request validation, authorization, and response rendering.
5. Use Alembic migrations for schema changes; do not alter schema from application startup.
6. Use environment/provider abstractions for Gemini, Groq, Paystack, Resend, B2, Telegram, and WhatsApp.
7. Keep monitoring, AI, payments, and scan records on PostgreSQL through the shared database.

## Security boundaries

- Production startup requires `SECRET_KEY`.
- Unsafe browser requests require a signed-session CSRF token.
- External signed webhooks are allowed separately by route-level signature verification.
- No Python user code is executed on the Flask server.
- Code Lab execution is browser-side Pyodide.
- The Kali worker remains allowlisted, bearer-authenticated, public-IP restricted, and non-exploitative.

## CSS boundaries

- `static/css/tokens.css`: spacing and font tokens.
- `static/css/components.css`: shared cards, buttons, and accessibility helpers.
- `static/css/pages-*.css`: page-specific styles.
- `theme.css`: semantic theme overrides.
- Legacy `style.css` remains temporarily as the compatibility bundle while selectors are migrated.
