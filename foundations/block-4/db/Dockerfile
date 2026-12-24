# Use the lightweight official PostgreSQL 17 image
FROM postgres:17-alpine

# Scripts in /docker-entrypoint-initdb.d/ run automatically
# the first time the database volume is initialized
COPY init.sql /docker-entrypoint-initdb.d/init.sql
