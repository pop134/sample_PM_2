"""Progress photo upload tests (WBS 1.2.3)."""

import shutil
from pathlib import Path

import pytest

# A minimal 1x1 PNG.
PNG_BYTES = bytes.fromhex(
    "89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4"
    "890000000a49444154789c6360000002000154a24f5f0000000049454e44ae426082"
)


@pytest.fixture(autouse=True)
def _clean_uploads():
    yield
    shutil.rmtree(Path("uploads"), ignore_errors=True)


def test_upload_and_list_photo(client, auth_headers):
    resp = client.post(
        "/api/v1/photos",
        headers=auth_headers,
        data={"taken_on": "2026-08-01", "caption": "week 1"},
        files={"file": ("front.png", PNG_BYTES, "image/png")},
    )
    assert resp.status_code == 201
    assert resp.json()["caption"] == "week 1"

    listing = client.get("/api/v1/photos", headers=auth_headers).json()
    assert len(listing) == 1


def test_upload_rejects_non_image(client, auth_headers):
    resp = client.post(
        "/api/v1/photos",
        headers=auth_headers,
        data={"taken_on": "2026-08-01"},
        files={"file": ("notes.txt", b"hello", "text/plain")},
    )
    assert resp.status_code == 415
