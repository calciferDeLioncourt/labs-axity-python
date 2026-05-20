"""
Tests integración orders.
"""


def test_dummy():

    assert True


def test_health_check(
    client,
) -> None:
    """
    Test endpoint health.
    """

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "okis",
    }


def test_login_success(
    client,
) -> None:
    """
    Test login exitoso.
    """

    response = client.post(
        "/auth/login",
        data={
            "username": "admin",
            "password": "admin123",
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert "access_token" in body

    assert body["token_type"] == "bearer"


def test_login_invalid(
    client,
) -> None:
    """
    Test login inválido.
    """

    response = client.post(
        "/auth/login",
        data={
            "username": "admin",
            "password": "wrong",
        },
    )

    assert response.status_code == 401


def test_create_order(
    client,
) -> None:
    """
    Test creación orden.
    """

    # Login
    login_response = client.post(
        "/auth/login",
        data={
            "username": "admin",
            "password": "admin123",
        },
    )

    token = login_response.json()["access_token"]

    # Crear order
    response = client.post(
        "/orders",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "customer_name": "Alberto",
            "items": [
                {
                    "product_name": "Teclado",
                    "quantity": 1,
                }
            ],
        },
    )

    assert response.status_code == 201

    body = response.json()

    assert body["customer_name"] == ("Alberto")


def test_create_order_validation(
    client,
) -> None:
    """
    Test validación order.
    """

    # Login
    login_response = client.post(
        "/auth/login",
        data={
            "username": "admin",
            "password": "admin123",
        },
    )

    token = login_response.json()["access_token"]

    response = client.post(
        "/orders",
        headers={
            "Authorization": f"Bearer {token}",
        },
        json={
            "customer_name": "Al",
            "items": [],
        },
    )

    assert response.status_code == 422
