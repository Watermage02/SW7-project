CREATE TABLE users(
	id SERIAL PRIMARY KEY,
	username VARCHAR(32) NOT NULL UNIQUE,
	password VARCHAR(64) NOT NULL UNIQUE
);

-- Insert Dummy Data / 
-- Since id is declared SERIAL,
-- it will take an incrementing value for each insert on it's own
INSERT INTO users( username, password)
VALUES
	('My name is','John'),
	('I am','Legend'),
	('Can we just talk','about the political and economic state of the world');
	
select *
from users;