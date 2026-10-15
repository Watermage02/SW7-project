CREATE TABLE classroom(
	id SERIAL PRIMARY KEY,
	classroom_name VARCHAR(10) NOT NULL 
);

-- Insert Dummy Data / 
-- Since id is declared SERIAL,
-- it will take an incrementing value for each insert on it's own
INSERT INTO classroom(classroom_name)
VALUES
	('2.2.120'),
	('2.3.124'),
	('2.1.006');

select *
from classroom;