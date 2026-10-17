CREATE TABLE alert(
	id SERIAL PRIMARY KEY,
	user_id INT NOT NULL,
	classroom_id INT NOT NULL,
	tstamp TIMESTAMP NOT NULL,
	measurement_type TEXT NOT NULL,
	FOREIGN KEY (user_id,classroom_id) REFERENCES users_classrooms(user_id,classroom_id)
);

-- Insert Dummy Data / 
-- Since we have established the foreign key constraint, 
-- last row we want to insert will throw error cause of this constraint
INSERT INTO alert( user_id, classroom_id, tstamp, measurement_type)
VALUES
	(1,1, '2026-10-12 11:00:59', 'temperature'),
	(1,2, '2026-10-09 15:12:23', 'co2'),
	(2,1, '2026-10-2 20:25:00', 'co2');
--	(4,1, '2026-3-5 3:1:3', 'humidity');

-- For the last insert value for tstamp, 
-- the row value will be translated to '2026-03-05 03:01:03' 

select *
from alert;