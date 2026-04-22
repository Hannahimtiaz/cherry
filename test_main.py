import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_arithmetic():
    cases = [
        ("What is 10 + 15?", "The sum is 25."),
        ("Calculate 12 * 4", "The product is 48."),
        ("Find 20 divided by 5", "The quotient is 4."),
        ("What is 5 x 5?", "The product is 25."),
        ("Difference between 10 and 5", "The difference is 5."),
        ("What is -5 - -3?", "The difference is -2."),
        ("Divide 10 by 0", "Invalid query."),
        ("What is 10 plus 15?", "The sum is 25."),
        ("Random text 10 subtract 2", "The difference is 8."),
        ("Gibberish query", "Invalid query."),
        ("10 / 2", "The quotient is 5."),
    ]
    
    for query, expected in cases:
        response = client.post("/v1/answer", json={"query": query})
        assert response.status_code == 200
        assert response.json() == {"answer": expected}

if __name__ == "__main__":
    pytest.main(["-v", "test_main.py"])
