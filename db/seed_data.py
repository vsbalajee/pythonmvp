from pathlib import Path
import sys
import toml
from uuid import uuid4


def seed_data():
    try:
        secrets_file = Path(".streamlit/secrets.toml")
        if not secrets_file.exists():
            print("Error: .streamlit/secrets.toml not found")
            sys.exit(1)

        secrets = toml.load(secrets_file)

        if "postgres" in secrets:
            print("Seeding Postgres database")
            seed_postgres(secrets["postgres"])
        elif "supabase" in secrets:
            print("Seeding Supabase database")
            seed_supabase(secrets["supabase"])
        else:
            print("Error: No database configuration found")
            sys.exit(1)

        print("\nSeed data inserted successfully!")

    except Exception as e:
        print(f"\nSeeding failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


def seed_supabase(config):
    from supabase import create_client

    url = config.get("SUPABASE_URL") or config.get("VITE_SUPABASE_URL")
    key = config.get("SUPABASE_SERVICE_ROLE_KEY") or config.get("SUPABASE_ANON_KEY")

    if not url or not key:
        print("Error: Supabase credentials missing")
        sys.exit(1)

    client = create_client(url, key)

    # Insert app metadata
    print("Inserting app metadata...")
    client.table("app_metadata").insert({
        "company_name": "vijisrini",
        "category": "Website",
        "website_name": "cyber portal"
    }).execute()
    print("[OK] app_metadata seeded")

    # Seed service
    print("Inserting service records...")
    client.table("service").insert({
        "title": "First Item",
        "slug": "Sample slug 1",
        "summary": "Sample summary 1",
        "category": "Value 1",
        "featured": True,
        "is_deleted": False
    }).execute()
    client.table("service").insert({
        "title": "Second Item",
        "slug": "Sample slug 2",
        "summary": "Sample summary 2",
        "category": "Value 2",
        "featured": False,
        "is_deleted": False
    }).execute()
    client.table("service").insert({
        "title": "Third Item",
        "slug": "Sample slug 3",
        "summary": "Sample summary 3",
        "category": "Value 3",
        "featured": True,
        "is_deleted": False
    }).execute()
    print("[OK] service seeded")

    # Seed case_study
    print("Inserting case_study records...")
    client.table("case_study").insert({
        "title": "First Item",
        "client_name": "John Smith",
        "industry": "Sample industry 1",
        "summary": "Sample summary 1",
        "content": "Sample description for item 1",
        "published": True,
        "is_deleted": False
    }).execute()
    client.table("case_study").insert({
        "title": "Second Item",
        "client_name": "Jane Doe",
        "industry": "Sample industry 2",
        "summary": "Sample summary 2",
        "content": "Sample description for item 2",
        "published": False,
        "is_deleted": False
    }).execute()
    client.table("case_study").insert({
        "title": "Third Item",
        "client_name": "Bob Wilson",
        "industry": "Sample industry 3",
        "summary": "Sample summary 3",
        "content": "Sample description for item 3",
        "published": True,
        "is_deleted": False
    }).execute()
    print("[OK] case_study seeded")

    # Seed blog_post
    print("Inserting blog_post records...")
    client.table("blog_post").insert({
        "title": "First Item",
        "slug": "Sample slug 1",
        "excerpt": "Sample excerpt 1",
        "content": "Sample description for item 1",
        "tags": "Sample tags 1",
        "status": "active",
        "is_deleted": False
    }).execute()
    client.table("blog_post").insert({
        "title": "Second Item",
        "slug": "Sample slug 2",
        "excerpt": "Sample excerpt 2",
        "content": "Sample description for item 2",
        "tags": "Sample tags 2",
        "status": "pending",
        "is_deleted": False
    }).execute()
    client.table("blog_post").insert({
        "title": "Third Item",
        "slug": "Sample slug 3",
        "excerpt": "Sample excerpt 3",
        "content": "Sample description for item 3",
        "tags": "Sample tags 3",
        "status": "completed",
        "is_deleted": False
    }).execute()
    print("[OK] blog_post seeded")

    # Seed advisory
    print("Inserting advisory records...")
    client.table("advisory").insert({
        "title": "First Item",
        "severity": "Value 1",
        "cve": "Sample cve 1",
        "content": "Sample description for item 1",
        "status": "active",
        "is_deleted": False
    }).execute()
    client.table("advisory").insert({
        "title": "Second Item",
        "severity": "Value 2",
        "cve": "Sample cve 2",
        "content": "Sample description for item 2",
        "status": "pending",
        "is_deleted": False
    }).execute()
    client.table("advisory").insert({
        "title": "Third Item",
        "severity": "Value 3",
        "cve": "Sample cve 3",
        "content": "Sample description for item 3",
        "status": "completed",
        "is_deleted": False
    }).execute()
    print("[OK] advisory seeded")

    # Seed asset_download
    print("Inserting asset_download records...")
    client.table("asset_download").insert({
        "title": "First Item",
        "asset_type": "Value 1",
        "file_url": "https://example.com/item1",
        "requires_email": "user1@example.com",
        "is_deleted": False
    }).execute()
    client.table("asset_download").insert({
        "title": "Second Item",
        "asset_type": "Value 2",
        "file_url": "https://example.com/item2",
        "requires_email": "user2@example.com",
        "is_deleted": False
    }).execute()
    client.table("asset_download").insert({
        "title": "Third Item",
        "asset_type": "Value 3",
        "file_url": "https://example.com/item3",
        "requires_email": "user3@example.com",
        "is_deleted": False
    }).execute()
    print("[OK] asset_download seeded")

    # Seed lead
    print("Inserting lead records...")
    client.table("lead").insert({
        "full_name": "John Smith",
        "email": "user1@example.com",
        "phone": "+1-555-000-100",
        "source": "Value 1",
        "status": "active",
        "notes": "Sample notes 1",
        "is_deleted": False
    }).execute()
    client.table("lead").insert({
        "full_name": "Jane Doe",
        "email": "user2@example.com",
        "phone": "+1-555-000-101",
        "source": "Value 2",
        "status": "pending",
        "notes": "Sample notes 2",
        "is_deleted": False
    }).execute()
    client.table("lead").insert({
        "full_name": "Bob Wilson",
        "email": "user3@example.com",
        "phone": "+1-555-000-102",
        "source": "Value 3",
        "status": "completed",
        "notes": "Sample notes 3",
        "is_deleted": False
    }).execute()
    print("[OK] lead seeded")

    # Seed team_member
    print("Inserting team_member records...")
    client.table("team_member").insert({
        "name": "John Smith",
        "designation": "Sample designation 1",
        "bio": "Sample bio 1",
        "photo_url": "https://example.com/item1",
        "is_deleted": False
    }).execute()
    client.table("team_member").insert({
        "name": "Jane Doe",
        "designation": "Sample designation 2",
        "bio": "Sample bio 2",
        "photo_url": "https://example.com/item2",
        "is_deleted": False
    }).execute()
    client.table("team_member").insert({
        "name": "Bob Wilson",
        "designation": "Sample designation 3",
        "bio": "Sample bio 3",
        "photo_url": "https://example.com/item3",
        "is_deleted": False
    }).execute()
    print("[OK] team_member seeded")

    # Seed testimonial
    print("Inserting testimonial records...")
    client.table("testimonial").insert({
        "client_name": "John Smith",
        "quote": "Sample quote 1",
        "rating": 100,
        "is_deleted": False
    }).execute()
    client.table("testimonial").insert({
        "client_name": "Jane Doe",
        "quote": "Sample quote 2",
        "rating": 200,
        "is_deleted": False
    }).execute()
    client.table("testimonial").insert({
        "client_name": "Bob Wilson",
        "quote": "Sample quote 3",
        "rating": 300,
        "is_deleted": False
    }).execute()
    print("[OK] testimonial seeded")

    # Seed subscriber
    print("Inserting subscriber records...")
    client.table("subscriber").insert({
        "email": "user1@example.com",
        "is_deleted": False
    }).execute()
    client.table("subscriber").insert({
        "email": "user2@example.com",
        "is_deleted": False
    }).execute()
    client.table("subscriber").insert({
        "email": "user3@example.com",
        "is_deleted": False
    }).execute()
    print("[OK] subscriber seeded")



def seed_postgres(config):
    import psycopg2

    conn = psycopg2.connect(
        host=config.get("DB_HOST", "localhost"),
        port=config.get("DB_PORT", 5432),
        database=config.get("DB_NAME", "postgres"),
        user=config.get("DB_USER", "postgres"),
        password=config.get("DB_PASSWORD", "")
    )

    cursor = conn.cursor()

    # Insert app metadata
    print("Inserting app metadata...")
    cursor.execute("""
        INSERT INTO app_metadata (company_name, category, website_name)
        VALUES (%s, %s, %s)
    """, ("vijisrini", "Website", "cyber portal"))
    conn.commit()
    print("[OK] app_metadata seeded")

    # Seed service
    print("Inserting service records...")
    cursor.execute("""
        INSERT INTO service (title, slug, summary, category, featured, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, ("First Item", "Sample slug 1", "Sample summary 1", "Value 1", True, False))
    cursor.execute("""
        INSERT INTO service (title, slug, summary, category, featured, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, ("Second Item", "Sample slug 2", "Sample summary 2", "Value 2", False, False))
    cursor.execute("""
        INSERT INTO service (title, slug, summary, category, featured, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, ("Third Item", "Sample slug 3", "Sample summary 3", "Value 3", True, False))
    conn.commit()
    print("[OK] service seeded")

    # Seed case_study
    print("Inserting case_study records...")
    cursor.execute("""
        INSERT INTO case_study (title, client_name, industry, summary, content, published, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, ("First Item", "John Smith", "Sample industry 1", "Sample summary 1", "Sample description for item 1", True, False))
    cursor.execute("""
        INSERT INTO case_study (title, client_name, industry, summary, content, published, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, ("Second Item", "Jane Doe", "Sample industry 2", "Sample summary 2", "Sample description for item 2", False, False))
    cursor.execute("""
        INSERT INTO case_study (title, client_name, industry, summary, content, published, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, ("Third Item", "Bob Wilson", "Sample industry 3", "Sample summary 3", "Sample description for item 3", True, False))
    conn.commit()
    print("[OK] case_study seeded")

    # Seed blog_post
    print("Inserting blog_post records...")
    cursor.execute("""
        INSERT INTO blog_post (title, slug, excerpt, content, tags, status, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, ("First Item", "Sample slug 1", "Sample excerpt 1", "Sample description for item 1", "Sample tags 1", "active", False))
    cursor.execute("""
        INSERT INTO blog_post (title, slug, excerpt, content, tags, status, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, ("Second Item", "Sample slug 2", "Sample excerpt 2", "Sample description for item 2", "Sample tags 2", "pending", False))
    cursor.execute("""
        INSERT INTO blog_post (title, slug, excerpt, content, tags, status, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, ("Third Item", "Sample slug 3", "Sample excerpt 3", "Sample description for item 3", "Sample tags 3", "completed", False))
    conn.commit()
    print("[OK] blog_post seeded")

    # Seed advisory
    print("Inserting advisory records...")
    cursor.execute("""
        INSERT INTO advisory (title, severity, cve, content, status, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, ("First Item", "Value 1", "Sample cve 1", "Sample description for item 1", "active", False))
    cursor.execute("""
        INSERT INTO advisory (title, severity, cve, content, status, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, ("Second Item", "Value 2", "Sample cve 2", "Sample description for item 2", "pending", False))
    cursor.execute("""
        INSERT INTO advisory (title, severity, cve, content, status, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, ("Third Item", "Value 3", "Sample cve 3", "Sample description for item 3", "completed", False))
    conn.commit()
    print("[OK] advisory seeded")

    # Seed asset_download
    print("Inserting asset_download records...")
    cursor.execute("""
        INSERT INTO asset_download (title, asset_type, file_url, requires_email, is_deleted)
        VALUES (%s, %s, %s, %s, %s)
    """, ("First Item", "Value 1", "https://example.com/item1", "user1@example.com", False))
    cursor.execute("""
        INSERT INTO asset_download (title, asset_type, file_url, requires_email, is_deleted)
        VALUES (%s, %s, %s, %s, %s)
    """, ("Second Item", "Value 2", "https://example.com/item2", "user2@example.com", False))
    cursor.execute("""
        INSERT INTO asset_download (title, asset_type, file_url, requires_email, is_deleted)
        VALUES (%s, %s, %s, %s, %s)
    """, ("Third Item", "Value 3", "https://example.com/item3", "user3@example.com", False))
    conn.commit()
    print("[OK] asset_download seeded")

    # Seed lead
    print("Inserting lead records...")
    cursor.execute("""
        INSERT INTO lead (full_name, email, phone, source, status, notes, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, ("John Smith", "user1@example.com", "+1-555-000-100", "Value 1", "active", "Sample notes 1", False))
    cursor.execute("""
        INSERT INTO lead (full_name, email, phone, source, status, notes, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, ("Jane Doe", "user2@example.com", "+1-555-000-101", "Value 2", "pending", "Sample notes 2", False))
    cursor.execute("""
        INSERT INTO lead (full_name, email, phone, source, status, notes, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, ("Bob Wilson", "user3@example.com", "+1-555-000-102", "Value 3", "completed", "Sample notes 3", False))
    conn.commit()
    print("[OK] lead seeded")

    # Seed team_member
    print("Inserting team_member records...")
    cursor.execute("""
        INSERT INTO team_member (name, designation, bio, photo_url, is_deleted)
        VALUES (%s, %s, %s, %s, %s)
    """, ("John Smith", "Sample designation 1", "Sample bio 1", "https://example.com/item1", False))
    cursor.execute("""
        INSERT INTO team_member (name, designation, bio, photo_url, is_deleted)
        VALUES (%s, %s, %s, %s, %s)
    """, ("Jane Doe", "Sample designation 2", "Sample bio 2", "https://example.com/item2", False))
    cursor.execute("""
        INSERT INTO team_member (name, designation, bio, photo_url, is_deleted)
        VALUES (%s, %s, %s, %s, %s)
    """, ("Bob Wilson", "Sample designation 3", "Sample bio 3", "https://example.com/item3", False))
    conn.commit()
    print("[OK] team_member seeded")

    # Seed testimonial
    print("Inserting testimonial records...")
    cursor.execute("""
        INSERT INTO testimonial (client_name, quote, rating, is_deleted)
        VALUES (%s, %s, %s, %s)
    """, ("John Smith", "Sample quote 1", 100, False))
    cursor.execute("""
        INSERT INTO testimonial (client_name, quote, rating, is_deleted)
        VALUES (%s, %s, %s, %s)
    """, ("Jane Doe", "Sample quote 2", 200, False))
    cursor.execute("""
        INSERT INTO testimonial (client_name, quote, rating, is_deleted)
        VALUES (%s, %s, %s, %s)
    """, ("Bob Wilson", "Sample quote 3", 300, False))
    conn.commit()
    print("[OK] testimonial seeded")

    # Seed subscriber
    print("Inserting subscriber records...")
    cursor.execute("""
        INSERT INTO subscriber (email, is_deleted)
        VALUES (%s, %s)
    """, ("user1@example.com", False))
    cursor.execute("""
        INSERT INTO subscriber (email, is_deleted)
        VALUES (%s, %s)
    """, ("user2@example.com", False))
    cursor.execute("""
        INSERT INTO subscriber (email, is_deleted)
        VALUES (%s, %s)
    """, ("user3@example.com", False))
    conn.commit()
    print("[OK] subscriber seeded")

    cursor.close()
    conn.close()


if __name__ == "__main__":
    seed_data()
