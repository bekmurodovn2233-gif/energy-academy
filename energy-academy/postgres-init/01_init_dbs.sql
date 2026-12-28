-- Initialize pgvector extension in primary database (eea_db)
CREATE EXTENSION IF NOT EXISTS vector;

-- Create test database if it does not exist
SELECT 'CREATE DATABASE eea_test'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'eea_test')\gexec

-- Initialize pgvector extension in test database (eea_test)
\connect eea_test
CREATE EXTENSION IF NOT EXISTS vector;
