# site used as source for setting test up : https://dzone.com/articles/build-simple-api-with-python-flask-and-sql
# run the test file: python -m pytest tests/test_app.py
from datetime import date, timedelta
import os
import unittest
from flask.cli import load_dotenv
import psycopg2
from run import app  
from unittest.mock import patch

load_dotenv()

class CO2ApiTestCase(unittest.TestCase):
    client_id = os.environ.get("TEST_CLIENT_ID")
    client_secret = os.environ.get("TEST_SECRET_TOKEN")


    def setUp(self):
        # set up test client
        app.testing = True  # put Flask in testing mode
        self.client = app.test_client()
        self.test_db = os.environ["TEST_DB_URL"]

        app.testing = True
        self.client = app.test_client()

        # every get_db_connection() call now connects to the test database
        env_patcher = patch.dict(os.environ, {"CONNECTION": self.test_db})
        env_patcher.start()
        self.addCleanup(env_patcher.stop)

        self.truncate_all()   # start from an empty database (also removes leftovers)
        self.seed()

        token_response = self.client.post(
            "/auth/token",
            json={"client_id": self.client_id, "client_secret": self.client_secret},
        )
        self.assertEqual(token_response.status_code, 200, token_response.get_data(as_text=True))
        token = token_response.get_json()["access_token"]
        self.auth_headers = {"Authorization": f"Bearer {token}"}

    def tearDown(self):
        self.truncate_all()
        

    def seed(self):
        conn = psycopg2.connect(self.test_db)
        try:
            with conn, conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO classroom (classroom_name) VALUES ('2.3.124')"
                )
                cur.execute(
                    "INSERT INTO users (username, password) VALUES ('leo', 'password')"
                )
                cur.execute(
                    "INSERT INTO device_classroom (device_id, classroom_id) VALUES (1,1)"
                )     
                cur.execute(
                    "INSERT INTO users_classrooms (user_id, classroom_id) VALUES (1,1)"
                )        
                cur.execute(
                    "INSERT INTO measurement (device_id, classroom_id,time,co2,temperature,humidity) VALUES (1,1,'2023-06-01',650,22.0,45.0)"
                )       
                self.seed_measurements(cur, device_id=1, classroom_id=1)
        finally:
            conn.close()

    def seed_measurements(self, cur, device_id=1, classroom_id=1, count=40):
            start = date(2025, 11, 26) - timedelta(days=count - 1)
            rows = [
                (
                    device_id,
                    classroom_id,
                    (start + timedelta(days=i)).isoformat(),              # one day apart
                    600 + 3 * i,                            # co2
                    round(22.0 + 0.01 * i, 2),              # temperature
                    round(45.0 + 0.03 * i, 2),              # humidity
                )
                for i in range(count)
            ]
            cur.executemany(
                """
                INSERT INTO measurement
                    (device_id, classroom_id, "time", co2, temperature, humidity)
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                rows,
            )
            cur.execute("SELECT COUNT(*) FROM measurement")
            print("rows in measurement after insert:", cur.fetchone()[0])

    def truncate_all(self):
        conn = psycopg2.connect(os.environ.get("TEST_DB_URL"))
        PROTECTED_TABLES = {"service_clients","devices","measurement"}   # tables that must never be emptied
        with conn, conn.cursor() as cur:
            cur.execute("""
                SELECT tablename FROM pg_tables
                WHERE schemaname = 'public'
            """)
            tables = [row[0] for row in cur.fetchall() if row[0] not in PROTECTED_TABLES]
            if tables:
                cur.execute(
                    "TRUNCATE " + ", ".join(f'"{t}"' for t in tables) + " RESTART IDENTITY CASCADE;"
                )
        conn.close()

    # ---------- /auth/token ----------

    def test_get_token_success(self):
        response = self.client.post(
            "/auth/token",
            json={"client_id": self.client_id, "client_secret": self.client_secret},
        )
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("access_token", data)   
        self.assertTrue(data["access_token"])

    def test_get_token_wrong_secret(self):
        response = self.client.post(
            "/auth/token",
            json={"client_id": self.client_id, "client_secret": "THISISAWRONGSECRET"},
        )
        self.assertEqual(response.status_code, 401)

    def test_get_token_unknown_client(self):
        response = self.client.post(
            "/auth/token",
            json={"client_id": "NOTEXITSTINGCLIENT", "client_secret": "WRONGSECRET"},
        )
        self.assertEqual(response.status_code, 401)

    def test_get_token_missing_secret(self):
        response = self.client.post(
            "/auth/token",
            json={"client_id": self.client_id},
        )
        self.assertEqual(response.status_code, 400)

    def test_get_token_no_body(self):
        response = self.client.post("/auth/token")
        self.assertEqual(response.status_code, 400)
    
    # ---------- /classRooms ----------

    def test_get_classrooms_success(self):
        """GET /classRooms should respond with HTTP 200 OK."""
        response = self.client.get("/classRooms")
        self.assertEqual(response.status_code, 200)

    def test_post_classrooms_no_auth_given(self):
        """POST /classRooms without a token should be rejected."""
        response = self.client.post("/classRooms")
        self.assertEqual(response.status_code, 401)

    def test_post_classrooms_success(self):
        response = self.client.post(
            "/classRooms", headers=self.auth_headers,
            json={"name": "Test Room"},
        )
        self.assertEqual(response.status_code, 201)
        # ---------- /users ----------
    def test_get_existing_users_success(self):
        """GET /users should respond with HTTP 200 OK."""
        response = self.client.get("/users", query_string={"username": "leo"})
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 1)  

    def test_get_non_existing_users_success(self):
        """GET /users should respond with HTTP 200 OK."""
        response = self.client.get("/users", query_string={"username": "testuser"})
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 0)  

    def test_post_users_no_auth_given(self):
        """POST /users without a token should be rejected."""
        response = self.client.post("/users")
        self.assertEqual(response.status_code, 401)

    def test_post_users_success(self):
        response = self.client.post(
            "/users", headers=self.auth_headers,
            json={"username": "Test User", "password": "TestPassword123"},
        )
        self.assertEqual(response.status_code, 201)

    def test_post_users_threshold_success(self):
        conn = psycopg2.connect(self.test_db)
        with conn, conn.cursor() as cur:
            cur.execute(
                "INSERT INTO classroom (classroom_name) VALUES ('2.3.128')"
            )
            cur.execute(
                "INSERT INTO users (username,password) VALUES ('testuser','TestPassword123')"
            )
        response = self.client.post(
            "/users/threshold", headers=self.auth_headers,
            json={"userid": "2", "classroom_id": "2", "humidity_threshold": 50.0, "co2_threshold": 800.0, "temperature_threshold": 25.0},
        )
        self.assertEqual(response.status_code, 201)

    # ---------- /forecasting ----------
    def test_get_forecasting_success(self):
        """GET /forecasting should respond with HTTP 200 OK."""
        response = self.client.get("/forecasting", query_string={"classroomname": "2.3.124", "requestedForecastingTime": 30})
        self.assertEqual(response.status_code, 200)

    def test_post_forecasting_no_auth_given(self):
        """POST /forecasting without a token should be rejected."""
        response = self.client.post("/forecasting")
        self.assertEqual(response.status_code, 401)

    def test_post_forecasting_success(self):
        response = self.client.post(
            "/forecasting", headers=self.auth_headers,
            json={"userid": "1", "classroomid": "1","requesttstamp": "2023-06-01T10:00:00Z", "co2": 400.5, "humidity": 45.2, "temperature": 22.3},
        )
        self.assertEqual(response.status_code, 201)

    # ---------- /measurements ----------
    def test_get_measurements_bydate_success(self):
        """GET /measurements should respond with HTTP 200 OK."""
        response = self.client.get("/measurements/by_date", query_string={"date": "2023-06-01"})
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 1) 

    def test_get_measurements_bydate_missing_date(self):
        """GET /measurements should respond with HTTP 400 Bad Request."""
        response = self.client.get("/measurements/by_date")
        self.assertEqual(response.status_code, 400)

    def test_get_measurements_bydate_invalid_date(self):
        """GET /measurements should respond with HTTP 400 Bad Request."""
        response = self.client.get("/measurements/by_date",  query_string={"date": "2024-07-01"})
        data = response.get_json()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(data), 0) 

    def test_post_measurements_success(self):
        response = self.client.post(
            "/measurements", headers=self.auth_headers,
            json={
                "device_id": "1",
                "classroom_id": "2.3.124",
                "time": "2026-11-27T10:00:00",
                "co2": 650,
                "temperature": 21.5,
                "humidity": 45.0,
            },
        )
        self.assertEqual(response.status_code, 201)

    def test_post_measurements_missing_fields(self):
        response = self.client.post(
            "/measurements", headers=self.auth_headers,
            json={"co2": 650},
        )
        self.assertEqual(response.status_code, 400)
