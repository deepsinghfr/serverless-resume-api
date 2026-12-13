import json
import os
import sys
from unittest.mock import patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("RESUME_TABLE", "test-resume")

import app


@patch("app.table")
def test_returns_personal_section(mock_table):
    mock_table.get_item.return_value = {
        "Item": {"PK": "RESUME", "SK": "PERSONAL", "data": {"name": "Test User"}}
    }
    result = app.lambda_handler({"pathParameters": {"section": "personal"}}, None)
    assert result["statusCode"] == 200
    assert json.loads(result["body"])["data"]["name"] == "Test User"


@patch("app.table")
def test_unknown_section_returns_404(mock_table):
    result = app.lambda_handler({"pathParameters": {"section": "unknown"}}, None)
    assert result["statusCode"] == 404
