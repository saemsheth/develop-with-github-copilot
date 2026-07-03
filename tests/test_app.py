from fastapi.testclient import TestClient

from src.app import app, reset_activities


def test_unregister_participant_from_activity():
    # Arrange
    reset_activities()
    client = TestClient(app)
    activity_name = "Chess Club"
    email = "michael@mergington.edu"

    # Act
    response = client.delete(f"/activities/{activity_name}/participants/{email}")
    payload = response.json()
    activities = client.get("/activities").json()

    # Assert
    assert response.status_code == 200
    assert payload["message"] == f"Removed {email} from {activity_name}"
    assert email not in activities[activity_name]["participants"]
