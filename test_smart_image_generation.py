"""Regression tests for natural-language image generation routing."""
import base64
from io import BytesIO
import os
from unittest import mock

import app as cyberlord
from PIL import Image


def test_natural_image_requests_are_detected():
    assert cyberlord._image_generation_intent("Create an image of a futuristic city")
    assert not cyberlord._image_generation_intent("Explain TCP handshake with a diagram")
    assert cyberlord._image_generation_intent("Turn your answer into an infographic")
    assert cyberlord._image_generation_intent("Edit this photo to use a dark background")
    assert not cyberlord._image_generation_intent("I want a picture of a futuristic city")
    assert not cyberlord._image_generation_intent("Show me pictures of Lagos")
    assert not cyberlord._image_generation_intent("Explain TCP handshake step by step")
    assert not cyberlord._image_generation_intent("Analyse this attached image")


def test_image_batch_count_is_bounded():
    assert cyberlord._requested_image_count("Create 3 images of a network") == 3
    assert cyberlord._requested_image_count("Make several variations") == 4
    assert cyberlord._requested_image_count("Make 9 pictures") == 4
    assert cyberlord._requested_image_count("Create one logo") == 1


def test_cybersecurity_visuals_are_classified_but_general_art_is_not():
    assert cyberlord._is_cybersecurity_visual_request("Create an image explaining phishing")
    assert cyberlord._is_cybersecurity_visual_request("/image ransomware awareness")
    assert not cyberlord._is_cybersecurity_visual_request("Create an image of a red fox")
    assert not cyberlord._is_cybersecurity_visual_request("Explain phishing email warning signs")


def test_cybersecurity_visuals_are_tutor_only_and_generated_offline():
    with mock.patch.object(cyberlord, "_generate_image_result") as online_generator:
        images, note = cyberlord._generate_images_from_answer(
            "Create an image explaining phishing", "A safe awareness lesson."
        )
        assert images == []
        assert "only in the Tutor" in note
        online_generator.assert_not_called()

        with mock.patch.object(cyberlord.requests, "request",
                                side_effect=AssertionError("offline visual must not use the network")):
            images, note = cyberlord._generate_images_from_answer(
                "Create an image explaining phishing", "A safe awareness lesson.",
                allow_cyber_images=True,
            )
        online_generator.assert_not_called()

    assert len(images) == 1 and images[0]["mime_type"] == "image/jpeg"
    raw = base64.b64decode(images[0]["data"], validate=True)
    with Image.open(BytesIO(raw)) as visual:
        assert visual.format == "JPEG" and visual.size == (1280, 720)
    assert "Created offline" in note


def test_general_image_provider_fallback_does_not_require_gemini_key():
    image = {"mime_type": "image/png", "data": base64.b64encode(b"image").decode("ascii")}
    with mock.patch.dict(os.environ, {"GEMINI_API_KEY": "", "CLOUDFLARE_ACCOUNT_ID": "",
                                      "CLOUDFLARE_API_TOKEN": ""}):
        with mock.patch.object(cyberlord, "_generate_image_result", return_value=([image], "provider")) as generate:
            images, note = cyberlord._generate_images_from_answer(
                "Create an image of a red fox", "A red fox on a hill."
            )
    assert images == [image] and note is None
    generate.assert_called_once()
