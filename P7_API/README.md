- to run test file, do it from the main folder and run: python -m pytest tests/test_app.py
- How to generate a new service_client that can authrize the API:
    1. Run this in the terminal :  python -c "import secrets; from werkzeug.security import generate_password_hash; s=secrets.token_urlsafe(32); print('SECRET:', s); print('HASH:', generate_password_hash(s))"
    2. run in the database: 
    INSERT INTO service_clients (client_id, secret_hash)
    VALUES (
    'The client id',
    'Here goes the HASH just generated'
     );
     3. the Secret is the one the service will get and use as the 'password' to get the token to access the endpoint