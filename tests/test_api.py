import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "EVA Agent"}

def test_ask_assistant_without_index():
    response = client.post("/assistant/ask", json={"query": "Qual a política da empresa?"})
    assert response.status_code == 200
    data = response.json()
    assert "answer" in data
    assert "evaluation" in data
    # Sem indexação, a avaliação de risco de alucinação deve ser alta e faithfulness 0
    assert data["evaluation"]["hallucination_risk"] == "high"