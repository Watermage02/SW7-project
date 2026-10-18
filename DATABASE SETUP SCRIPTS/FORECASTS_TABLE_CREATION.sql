CREATE TABLE forecasts(
	id SERIAL PRIMARY KEY,
	user_id INT NOT NULL,
	classroom_id INT NOT NULL,
	request_tstamp TIMESTAMP NOT NULL,
	co2 INT NOT NULL,
	temperature DECIMAL NOT NULL,	
	humidity DECIMAL NOT NULL,
	FOREIGN KEY (user_id,classroom_id) REFERENCES users_classrooms(user_id,classroom_id)
);

-- Insert Dummy Data / 
-- Since we have established the foreign key constraint, 
-- last row we want to insert will throw error cause of this constraint
INSERT INTO forecasts( user_id, classroom_id, request_tstamp, temperature, co2, humidity)
VALUES
	(1,1, '2026-10-12 11:00:59',30, 40, 55),
	(1,2, '2026-10-09 15:12:23', 27, 20, 30),
	(2,1, '2026-10-2 20:25:00', 40, 80, 70);
-- (4,1, '2026-3-5 3:1:3', 40, 80, 70);

-- For the last insert value for request_tstamp, 
-- the row value will be translated to '2026-03-05 03:01:03' 

select *
from forecasts;