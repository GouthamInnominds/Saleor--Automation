import allure
import pytest


@allure.feature("Checkout & Order Integration")
@pytest.mark.integration
def test_channels_available_for_checkout(admin_api_client):
    query = """
    query {
        channels {
            id
            slug
            isActive
            currencyCode
        }
    }
    """
    result = admin_api_client.execute(query)
    assert "errors" not in result
    channels = result["data"]["channels"]
    assert isinstance(channels, list)
