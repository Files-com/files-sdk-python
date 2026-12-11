import unittest
from tests.base import TestBase
from files_sdk import automation_form_filler_preview


class AutomationFormFillerPreviewTest(TestBase):
    # Instance Methods

    # Static Methods
    def test_find(self):
        id = 12345
        params = {
            "id": 12345,
        }
        result = automation_form_filler_preview.find(id, params)
        self.assert_returns(automation_form_filler_preview.find, result)
        self.assert_typed(result)

    def test_create(self):
        params = {
            "mode": "foo",
            "template_file": "foo",
        }
        result = automation_form_filler_preview.create(params)
        self.assert_returns(automation_form_filler_preview.create, result)
        self.assert_typed(result)


if __name__ == "__main__":
    unittest.main()
