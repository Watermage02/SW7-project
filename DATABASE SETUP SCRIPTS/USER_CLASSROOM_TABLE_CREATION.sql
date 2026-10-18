CREATE TABLE users_classrooms(
	user_id INT NOT NULL REFERENCES users(id),
	classroom_id INT NOT NULL REFERENCES classroom(id),
	co2_threshold INT,
	temperature_threshold DECIMAL,
	humidity_threshold DECIMAL,
	PRIMARY KEY (user_id,classroom_id)
);

-- Insert Dummy Data / 
-- Since we have established the foreign key constraint, last row we want to insert
-- will throw error cause of this constraint (there isn't a user with id = 4, for the dummy set)
INSERT INTO users_classrooms( user_id, classroom_id, temperature_threshold, co2_threshold, humidity_threshold)
VALUES
	(1,1, 30, 40, 55),
	(1,2, 27, 20, 30),
	(2,1, 40, 80, 70);
--	(4,1, 40, 80, 70);
	
select *
from users_classrooms;