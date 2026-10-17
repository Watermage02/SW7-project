CREATE TABLE devices(
	id SERIAL PRIMARY KEY,
	serial_number INT NOT NULL
);

-- Insert Dummy Data / 
-- Since id is declared SERIAL,
-- it will take an incrementing value for each insert on it's own
INSERT INTO devices(serial_number)
VALUES
	(1),
	(2),
	(3);


select *
from devices;