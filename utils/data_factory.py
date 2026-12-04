from faker import Faker

fake = Faker()


def random_email(domain: str = "example.com") -> str:
    return f"test_{fake.user_name()}_{fake.random_int(1000, 9999)}@{domain}"


def random_address() -> dict:
    return {
        "firstName": fake.first_name(),
        "lastName": fake.last_name(),
        "streetAddress1": fake.street_address(),
        "city": fake.city(),
        "postalCode": fake.postcode(),
        "country": "US",
        "countryArea": "CA",
        "phone": "+12025550199",
    }
