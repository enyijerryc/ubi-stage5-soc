import json
import pytest

def test_auth_fixture_normalization():
    # 1. Load the expected answers from the public fixture
    with open("project/tests/fixtures/schema-fixtures.json", "r") as f:
        fixtures = json.load(f)
    
    # Grab the first AUTH example
    expected_event_type = "auth_success" 
    
    # 2. This is where your future DuckDB adapter/normalizer will go
    # result = my_duckdb_auth_normalizer(raw_data)
    
    # 3. Force a failure to prove the test framework is catching it
    assert False, "Failure expected: AUTH adapter is not yet implemented"