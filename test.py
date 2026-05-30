from app import create_app
import unittest


class TestPoll(unittest.TestCase):
    # setup client
    def setUp(self):
        # create new app instance
        self.app = create_app()
        self.app.testing = True
        self.client = self.app.test_client()

    def test_index(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_create_poll(self):
        response = self.client.get('/poll/new')
        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
