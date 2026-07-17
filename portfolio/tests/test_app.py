import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app
from config import TestConfig


def test_home_page_renders():
    app = create_app(TestConfig)

    with app.test_client() as client:
        response = client.get("/")
        assert response.status_code == 200
        assert b"Muthumari A" in response.data


def test_static_assets_are_served():
    app = create_app(TestConfig)

    with app.test_client() as client:
        css_response = client.get("/static/css/style.css")
        js_response = client.get("/static/js/script.js")
        resume_response = client.get("/static/resume/muthumari_resume.txt")

        assert css_response.status_code == 200
        assert js_response.status_code == 200
        assert resume_response.status_code == 200
