CREATE TABLE measurement(
	id SERIAL,
	device_id INT NOT NULL,
	classroom_id INT NOT NULL,
	time TIMESTAMPTZ NOT NULL,
	co2 INT NOT NULL,
	temperature DECIMAL NOT NULL,
	humidity DECIMAL NOT NULL,
	PRIMARY KEY (device_id, classroom_id, time),
	FOREIGN KEY (device_id) REFERENCES devices(id),
	FOREIGN KEY (classroom_id) REFERENCES classroom(id)
)WITH (timescaledb.hypertable);


-- Insert Dummy Data / 
-- Since we have established the foreign key constraint, 
-- last row we want to insert will throw error cause of this constraint
INSERT INTO measurement( device_id, classroom_id, time, co2, temperature, humidity)
VALUES
	( 1,1, '2004-10-19 10:23:54+02', 1000, 30, 23),
	( 1,2, '2026-10-09 15:12:23', 2500, 20, 55),
	( 2,1, '2004-10-19 23:00:00+05', 3129, 25, 70);
--	( 4,1, '2026-3-5 3:1:3', 3129, 25, 71);

-- For the last insert value for tstamp, 
-- the row value will be translated to '2026-03-05 03:01:03' 

select *
from measurement;