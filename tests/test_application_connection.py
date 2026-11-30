import unittest
from tests.base import TestBase
from files_sdk.models import ApplicationConnection
from files_sdk import application_connection


class ApplicationConnectionTest(TestBase):
    # Instance Methods
    def test_instance_update(self):
        params = {
            "id": 12345,
        }
        application_connection = ApplicationConnection(params)
        result = application_connection.update(params)
        self.assert_returns(ApplicationConnection.update, result)
        self.assert_typed(application_connection)

    def test_instance_delete(self):
        params = {
            "id": 12345,
        }
        application_connection = ApplicationConnection(params)
        application_connection.delete(params)
        self.assert_typed(application_connection)

    # Static Methods
    def test_list(self):
        result = application_connection.list()
        self.assert_returns(application_connection.list, result)
        self.assert_typed(result)

    def test_find(self):
        id = 12345
        params = {
            "id": 12345,
        }
        result = application_connection.find(id, params)
        self.assert_returns(application_connection.find, result)
        self.assert_typed(result)

    def test_create(self):
        params = {
            "name": "foo",
            "application_key": "foo",
            "origin": "foo",
        }
        result = application_connection.create(params)
        self.assert_returns(application_connection.create, result)
        self.assert_typed(result)

    def test_update(self):
        id = 12345
        params = {
            "id": 12345,
        }
        result = application_connection.update(id, params)
        self.assert_returns(application_connection.update, result)
        self.assert_typed(result)

    def test_delete(self):
        id = 12345
        params = {
            "id": 12345,
        }
        result = application_connection.delete(id, params)
        self.assert_returns(application_connection.delete, result)
        self.assert_typed(result)


if __name__ == "__main__":
    unittest.main()
