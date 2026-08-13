ALTER TABLE users ADD COLUMN display_name text NOT NULL;
UPDATE users SET display_name = email;
DROP TABLE old_sessions;
