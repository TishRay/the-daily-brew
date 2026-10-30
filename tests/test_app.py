"""
home end point works
"""
def test_home_endpoint_returns_200(web_client):
    response = web_client.get("/")

    assert response.status_code == 200