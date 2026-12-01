# Database migrations

Schema changes must be introduced with Alembic migrations rather than
`ALTER TABLE` calls during Flask startup.

Recommended process:

1. Initialize Alembic against `app.db`.
2. Generate a baseline migration from the current SQLAlchemy models.
3. Run migrations as a Render release command before Gunicorn starts.
4. Add one migration per reversible schema change.
5. Back up PostgreSQL before migration deployment.
6. Test migrations against both SQLite and PostgreSQL.
