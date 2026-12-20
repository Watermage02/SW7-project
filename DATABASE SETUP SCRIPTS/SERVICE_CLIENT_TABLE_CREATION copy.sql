CREATE TABLE service_clients (
    id SERIAL PRIMARY KEY,
    client_id VARCHAR(100) UNIQUE NOT NULL,
    secret_hash TEXT NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);

-- Insert Dummy Data / 
INSERT INTO service_clients (client_id, secret_hash)
    VALUES (
    'The client id',
    'Here goes the HASH generated'
     );
select *
from service_clients;