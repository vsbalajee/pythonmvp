/*
  # Initial Schema Migration

  1. New Tables
    - `service`
    - `case_study`
    - `blog_post`
    - `advisory`
    - `asset_download`
    - `lead`
    - `team_member`
    - `testimonial`
    - `subscriber`

  2. Security
    - Enable RLS on all tables
    - Add policies for authenticated users
*/

CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE IF NOT EXISTS app_metadata (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_name VARCHAR(255) NOT NULL,
  category VARCHAR(100) NOT NULL,
  website_name VARCHAR(255) NOT NULL,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

ALTER TABLE app_metadata ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'app_metadata' AND policyname = 'Users can read app_metadata'
  ) THEN
    CREATE POLICY "Users can read app_metadata"
      ON app_metadata
      FOR SELECT
      USING (TRUE);
  END IF;
END $$;

CREATE TABLE IF NOT EXISTS service (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title VARCHAR(120) NOT NULL UNIQUE,
  slug VARCHAR(120) NOT NULL UNIQUE,
  summary VARCHAR(240) NOT NULL,
  category VARCHAR(50),
  featured BOOLEAN DEFAULT false,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW(),
  is_deleted BOOLEAN DEFAULT FALSE
);

ALTER TABLE service ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'service' AND policyname = 'Users can read service'
  ) THEN
    CREATE POLICY "Users can read service"
      ON service
      FOR SELECT
      USING (is_deleted = FALSE);
  END IF;
END $$;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'service' AND policyname = 'Users can insert service'
  ) THEN
    CREATE POLICY "Users can insert service"
      ON service
      FOR INSERT
      WITH CHECK (TRUE);
  END IF;
END $$;

CREATE TABLE IF NOT EXISTS case_study (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title VARCHAR(140) NOT NULL UNIQUE,
  client_name VARCHAR(120) NOT NULL,
  industry VARCHAR(80) NOT NULL,
  summary VARCHAR(300) NOT NULL,
  content TEXT NOT NULL,
  published BOOLEAN DEFAULT true,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW(),
  is_deleted BOOLEAN DEFAULT FALSE
);

ALTER TABLE case_study ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'case_study' AND policyname = 'Users can read case_study'
  ) THEN
    CREATE POLICY "Users can read case_study"
      ON case_study
      FOR SELECT
      USING (is_deleted = FALSE);
  END IF;
END $$;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'case_study' AND policyname = 'Users can insert case_study'
  ) THEN
    CREATE POLICY "Users can insert case_study"
      ON case_study
      FOR INSERT
      WITH CHECK (TRUE);
  END IF;
END $$;

CREATE TABLE IF NOT EXISTS blog_post (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title VARCHAR(160) NOT NULL UNIQUE,
  slug VARCHAR(160) NOT NULL UNIQUE,
  excerpt VARCHAR(240) NOT NULL,
  content TEXT NOT NULL,
  tags TEXT[],
  status VARCHAR(50) DEFAULT 'draft',
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW(),
  is_deleted BOOLEAN DEFAULT FALSE
);

ALTER TABLE blog_post ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'blog_post' AND policyname = 'Users can read blog_post'
  ) THEN
    CREATE POLICY "Users can read blog_post"
      ON blog_post
      FOR SELECT
      USING (is_deleted = FALSE);
  END IF;
END $$;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'blog_post' AND policyname = 'Users can insert blog_post'
  ) THEN
    CREATE POLICY "Users can insert blog_post"
      ON blog_post
      FOR INSERT
      WITH CHECK (TRUE);
  END IF;
END $$;

CREATE TABLE IF NOT EXISTS advisory (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title VARCHAR(160) NOT NULL UNIQUE,
  severity VARCHAR(50) DEFAULT 'medium',
  cve VARCHAR(40),
  content TEXT NOT NULL,
  status VARCHAR(50) DEFAULT 'draft',
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW(),
  is_deleted BOOLEAN DEFAULT FALSE
);

ALTER TABLE advisory ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'advisory' AND policyname = 'Users can read advisory'
  ) THEN
    CREATE POLICY "Users can read advisory"
      ON advisory
      FOR SELECT
      USING (is_deleted = FALSE);
  END IF;
END $$;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'advisory' AND policyname = 'Users can insert advisory'
  ) THEN
    CREATE POLICY "Users can insert advisory"
      ON advisory
      FOR INSERT
      WITH CHECK (TRUE);
  END IF;
END $$;

CREATE TABLE IF NOT EXISTS asset_download (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title VARCHAR(140) NOT NULL UNIQUE,
  asset_type VARCHAR(50) NOT NULL,
  file_url VARCHAR(240) NOT NULL,
  requires_email BOOLEAN DEFAULT true,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW(),
  is_deleted BOOLEAN DEFAULT FALSE
);

ALTER TABLE asset_download ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'asset_download' AND policyname = 'Users can read asset_download'
  ) THEN
    CREATE POLICY "Users can read asset_download"
      ON asset_download
      FOR SELECT
      USING (is_deleted = FALSE);
  END IF;
END $$;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'asset_download' AND policyname = 'Users can insert asset_download'
  ) THEN
    CREATE POLICY "Users can insert asset_download"
      ON asset_download
      FOR INSERT
      WITH CHECK (TRUE);
  END IF;
END $$;

CREATE TABLE IF NOT EXISTS lead (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  full_name VARCHAR(120) NOT NULL,
  email VARCHAR(255) NOT NULL,
  phone VARCHAR(20),
  source VARCHAR(50) DEFAULT 'contact_form',
  status VARCHAR(50) DEFAULT 'new',
  notes VARCHAR(300),
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW(),
  is_deleted BOOLEAN DEFAULT FALSE
);

ALTER TABLE lead ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'lead' AND policyname = 'Users can read lead'
  ) THEN
    CREATE POLICY "Users can read lead"
      ON lead
      FOR SELECT
      USING (is_deleted = FALSE);
  END IF;
END $$;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'lead' AND policyname = 'Users can insert lead'
  ) THEN
    CREATE POLICY "Users can insert lead"
      ON lead
      FOR INSERT
      WITH CHECK (TRUE);
  END IF;
END $$;

CREATE TABLE IF NOT EXISTS team_member (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name VARCHAR(120) NOT NULL,
  designation VARCHAR(120) NOT NULL,
  bio VARCHAR(400),
  photo_url VARCHAR(240),
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW(),
  is_deleted BOOLEAN DEFAULT FALSE
);

ALTER TABLE team_member ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'team_member' AND policyname = 'Users can read team_member'
  ) THEN
    CREATE POLICY "Users can read team_member"
      ON team_member
      FOR SELECT
      USING (is_deleted = FALSE);
  END IF;
END $$;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'team_member' AND policyname = 'Users can insert team_member'
  ) THEN
    CREATE POLICY "Users can insert team_member"
      ON team_member
      FOR INSERT
      WITH CHECK (TRUE);
  END IF;
END $$;

CREATE TABLE IF NOT EXISTS testimonial (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  client_name VARCHAR(120) NOT NULL,
  quote VARCHAR(400) NOT NULL,
  rating INTEGER,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW(),
  is_deleted BOOLEAN DEFAULT FALSE
);

ALTER TABLE testimonial ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'testimonial' AND policyname = 'Users can read testimonial'
  ) THEN
    CREATE POLICY "Users can read testimonial"
      ON testimonial
      FOR SELECT
      USING (is_deleted = FALSE);
  END IF;
END $$;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'testimonial' AND policyname = 'Users can insert testimonial'
  ) THEN
    CREATE POLICY "Users can insert testimonial"
      ON testimonial
      FOR INSERT
      WITH CHECK (TRUE);
  END IF;
END $$;

CREATE TABLE IF NOT EXISTS subscriber (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email VARCHAR(255) NOT NULL UNIQUE,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW(),
  is_deleted BOOLEAN DEFAULT FALSE
);

ALTER TABLE subscriber ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'subscriber' AND policyname = 'Users can read subscriber'
  ) THEN
    CREATE POLICY "Users can read subscriber"
      ON subscriber
      FOR SELECT
      USING (is_deleted = FALSE);
  END IF;
END $$;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies WHERE tablename = 'subscriber' AND policyname = 'Users can insert subscriber'
  ) THEN
    CREATE POLICY "Users can insert subscriber"
      ON subscriber
      FOR INSERT
      WITH CHECK (TRUE);
  END IF;
END $$;

ALTER TABLE case_study
  ADD COLUMN IF NOT EXISTS service_id UUID
  REFERENCES service(id) ON DELETE SET NULL;

ALTER TABLE lead
  ADD COLUMN IF NOT EXISTS asset_id UUID
  REFERENCES asset_download(id) ON DELETE SET NULL;
