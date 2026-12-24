-- Create the messages table if it does not already exist
CREATE TABLE IF NOT EXISTS messages (
    id SERIAL PRIMARY KEY,
    content TEXT NOT NULL
);

-- Insert the starter row only if it is not already present (safe to re-run)
INSERT INTO messages (content)
SELECT 'Hello from Postgres!'
WHERE NOT EXISTS (
    SELECT 1 FROM messages WHERE content = 'Hello from Postgres!'
);
