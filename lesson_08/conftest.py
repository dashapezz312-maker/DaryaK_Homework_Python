import pytest
import os
from dotenv import load_dotenv
from lesson_08.yougile_api import YouGileApi

load_dotenv()

BASE_URL = "https://ru.yougile.com/"


@pytest.fixture(scope="session")
def api_client():
    token = os.getenv("YOUGILE_API_KEY")

    if not token:
        pytest.fail("Не найден YOUGILE_API_KEY в файле .env")

    return YouGileApi(BASE_URL, token)
