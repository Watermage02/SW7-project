CREATE TABLE device_classroom(
	device_id INT NOT NULL REFERENCES devices(id),
	classroom_id INT NOT NULL REFERENCES classroom(id),
	PRIMARY KEY (device_id, classroom_id)
);

-- Insert Dummy Data / 
INSERT INTO device_classroom(device_id, classroom_id)
VALUES
	(1, 2),
	(2,5),
	(2,2);

select *
from device_classroom;