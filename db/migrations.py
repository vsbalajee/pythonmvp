from pathlib import Path
import os
import sys
import toml


def apply_migrations():
    try:
        secrets_file = Path(".streamlit/secrets.toml")
        if not secrets_file.exists():
            print("Error: .streamlit/secrets.toml not found")
            sys.exit(1)

        secrets = toml.load(secrets_file)

        if "postgres" in secrets:
            print("Using Postgres database")
            apply_postgres_migrations(secrets["postgres"])
        elif "supabase" in secrets:
            print("Using Supabase database")
            apply_supabase_migrations(secrets["supabase"])
        else:
            print("Error: No database configuration found in secrets.toml")
            sys.exit(1)

        print("\nAll migrations completed successfully!")

    except Exception as e:
        print(f"\nMigration failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


def apply_supabase_migrations(config):
    import psycopg2

    url = config.get("SUPABASE_URL") or config.get("VITE_SUPABASE_URL")
    service_key = config.get("SUPABASE_SERVICE_ROLE_KEY")

    if not url or not service_key:
        print("Error: SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY required")
        sys.exit(1)

    # Extract connection details from Supabase URL
    # Format: https://xxx.supabase.co -> xxx.supabase.co
    db_host = url.replace("https://", "").replace("http://", "")
    db_name = "postgres"
    db_user = "postgres"
    db_password = service_key
    db_port = 5432

    conn = psycopg2.connect(
        host=db_host,
        port=db_port,
        database=db_name,
        user=db_user,
        password=db_password
    )

    migrations_dir = Path("migrations")

    if not migrations_dir.exists():
        print("No migrations directory found")
        conn.close()
        return

    migration_files = sorted(migrations_dir.glob("*.sql"))

    for migration_file in migration_files:
        print(f"Applying: {migration_file.name}")

        with open(migration_file, "r", encoding="utf-8") as f:
            sql_content = f.read()

        try:
            with conn.cursor() as cursor:
                cursor.execute(sql_content)
                conn.commit()
            print(f"[OK] {migration_file.name} applied")
        except Exception as e:
            conn.rollback()
            print(f"[ERROR] {migration_file.name} failed: {e}")
            raise

    conn.close()


def apply_postgres_migrations(config):
    import psycopg2

    conn = psycopg2.connect(
        host=config.get("DB_HOST", "localhost"),
        port=config.get("DB_PORT", 5432),
        database=config.get("DB_NAME", "postgres"),
        user=config.get("DB_USER", "postgres"),
        password=config.get("DB_PASSWORD", "")
    )

    migrations_dir = Path("migrations")

    if not migrations_dir.exists():
        print("No migrations directory found")
        conn.close()
        return

    migration_files = sorted(migrations_dir.glob("*.sql"))

    for migration_file in migration_files:
        print(f"Applying: {migration_file.name}")

        with open(migration_file, "r", encoding="utf-8") as f:
            sql_content = f.read()

        try:
            with conn.cursor() as cursor:
                cursor.execute(sql_content)
                conn.commit()
            print(f"[OK] {migration_file.name} applied")
        except Exception as e:
            conn.rollback()
            print(f"[ERROR] {migration_file.name} failed: {e}")
            raise

    conn.close()


if __name__ == "__main__":
    apply_migrations()
