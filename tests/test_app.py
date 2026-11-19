# site used as source for setting test up : https://dzone.com/articles/build-simple-api-with-python-flask-and-sql
import unittest
from run import app  

class CO2ApiTestCase(unittest.TestCase):
    def setUp(self):
        # set up test client
        app.testing = True  # put Flask in testing mode
        self.client = app.test_client()

    def test_get_classrooms_status_code(self):
        """GET /classrooms should respond with HTTP 200 OK."""
        response = self.client.get('/classRooms')
        self.assertEqual(response.status_code, 200)