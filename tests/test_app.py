"""
home end point works
"""
def test_home_endpoint_returns_200(web_client):
    response = web_client.get("/")

    assert response.status_code == 200


"""
there are 24 normal doors and 1 christmas day door
"""
def test_homepage_displays_25_doors(web_client):
    response = web_client.get("/")

    assert response.status_code == 200
    assert response.text.count('class="advent-door"') == 24
    assert response.text.count('class="christmas-day-door') == 1

"""
days 1 and 25 are included but not day 26
"""
def test_days_1_and_25_are_displayed_not_26(web_client):
    response = web_client.get("/")
    
    assert response.status_code == 200
    assert "Day 1" in response.text
    assert "Day 25" in response.text
    assert "Day 26" not in response.text
