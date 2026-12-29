import unittest
import json
import os
import sys
from unittest.mock import MagicMock, patch

# Tell Python where to find the Lambda function
sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "../terraform/lambda"
        )
    )
)


class TestVisitorCounter(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Set a test table name
        os.environ["TABLE_NAME"] = "test-visitor-counter"

        # Mock boto3 before importing Lambda
        cls.boto3_patcher = patch("boto3.resource")
        cls.mock_resource = cls.boto3_patcher.start()

        import lambda_function

        cls.lambda_module = lambda_function
        cls.mock_table = cls.mock_resource.return_value.Table.return_value

    @classmethod
    def tearDownClass(cls):
        cls.boto3_patcher.stop()

    def setUp(self):
        self.mock_table.reset_mock()

        self.mock_table.update_item.return_value = {
            "Attributes": {
                "visitor_count": 5
            }
        }

    def test_status_code(self):
        response = self.lambda_module.lambda_handler({}, None)

        self.assertEqual(response["statusCode"], 200)

    def test_visitor_count(self):
        response = self.lambda_module.lambda_handler({}, None)

        body = json.loads(response["body"])

        self.assertEqual(body["count"], 5)

    def test_dynamodb_update(self):
        self.lambda_module.lambda_handler({}, None)

        self.mock_table.update_item.assert_called_once_with(
            Key={"id": "visitors"},
            UpdateExpression="ADD visitor_count :increment",
            ExpressionAttributeValues={":increment": 1},
            ReturnValues="UPDATED_NEW"
        )


if __name__ == "__main__":
    unittest.main()