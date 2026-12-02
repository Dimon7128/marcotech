from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_unexpected_request_field_is_rejected():
    response = client.post(
        "/predict", json={"message": "Meeting at five"}
    )
    assert response.status_code == 422
 in addition after it complete i want to add "broken_ci" exercise CI that go throuth and push to docker hub but 
The CI not checking all the things (right now we have 3 tests) and i want to show things the CI not checking like  more shema validation problems 
Static analysis (To insrer password in the 