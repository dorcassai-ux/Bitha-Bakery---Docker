import os
import unittest

os.environ.setdefault("SECRET_KEY", "test-secret-key")

from app import app


class BakeryAppTests(unittest.TestCase):

	def setUp(self):
		app.config["TESTING"] = True
		self.client = app.test_client()

	def test_homepage(self):
		response = self.client.get("/")
		self.assertEqual(response.status_code, 200)

	def test_login_page(self):
		response = self.client.get("/login")
		self.assertEqual(response.status_code, 200)

	def test_orders_page(self):
		response = self.client.get("/orders")
		self.assertEqual(response.status_code, 200)

	def test_owner_page(self):
		response = self.client.get("/owner")
		self.assertEqual(response.status_code, 200)

	def test_not_found(self):
		response = self.client.get("/unknown-page")
		self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
	unittest.main()
