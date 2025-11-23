from app import create_app


def create_test_app():
    app = create_app()
    app.config["TESTING"] = True
    app.config["ENCRYPTION_KEY"] = b"3" * 32
    return app


def test_encrypt_endpoint():
    app = create_test_app()
    client = app.test_client()

    resp = client.post("/api/encrypt", json={"plaintext": "abc"})
    assert resp.status_code == 200
    data = resp.get_json()
    assert "nonce" in data and "ciphertext" in data


def test_decrypt_missing_fields():
    app = create_test_app()
    client = app.test_client()

    resp = client.post("/api/decrypt", json={})
    assert resp.status_code == 400
    data = resp.get_json()
    assert "error" in data


def test_benchmark_endpoint():
    app = create_test_app()
    client = app.test_client()

    resp = client.post("/api/benchmark", json={"operations": 50, "workers": 2})
    assert resp.status_code == 200
    data = resp.get_json()
    assert "total_operations" in data
    assert data["total_operations"] == 50
