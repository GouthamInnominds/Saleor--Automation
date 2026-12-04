import allure
import pytest


@allure.feature("Shop & Catalog API")
@pytest.mark.api
@pytest.mark.smoke
def test_shop_info_query(api_client):
    query = """
    query {
        shop {
            name
            defaultCountry { code country }
        }
    }
    """
    result = api_client.execute(query)
    assert "errors" not in result
    assert result["data"]["shop"]["name"] is not None
