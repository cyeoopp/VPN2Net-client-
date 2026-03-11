import pathlib
import sys

from fastapi.testclient import TestClient

repo_root = pathlib.Path(__file__).resolve().parents[4]
server_root = pathlib.Path(__file__).resolve().parents[2]
for p in (str(repo_root), str(server_root)):
    if p not in sys.path:
        sys.path.insert(0, p)

from app.main import app


client = TestClient(app)


def test_health() -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
