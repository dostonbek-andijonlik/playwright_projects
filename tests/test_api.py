import pytest
from playwright.sync_api import Playwright, APIRequestContext

def test_get_user_details(playwright: Playwright):
    requst_context = playwright.request.new_context(
        base_url="https://jsonplaceholder.typicode.com"
    )

    response = requst_context.get("/users/1")

    assert response.ok
    user_data = response.json()
    print(f"\nFoydalanuvchi ismi: {user_data['name']}")

    assert user_data["name"] == "Leanne Graham"
    requst_context.dispose()