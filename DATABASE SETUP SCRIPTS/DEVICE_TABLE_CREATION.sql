CREATE TABLE devices(
	id SERIAL ,
	serial_number INT PRIMARY KEY NOT NULL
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