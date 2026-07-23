from pathlib import Path

from django.conf import settings

from whatsapp.utils.logger import logger


class PlaywrightService:

    def __init__(self):

        self.browser_profile = (
            Path(settings.BASE_DIR) / "browser_profile"
        )

        self.browser_profile.mkdir(
            exist_ok=True
        )

    def publish_image(
        self,
        channel_name,
        image_path,
        caption="",
    ):

        logger.info(
            f"Publishing image to channel: {channel_name}"
        )

        logger.info(
            f"Image: {image_path}"
        )

        logger.info(
            f"Caption: {caption}"
        )

        # TODO:
        # Open browser
        # Open WhatsApp
        # Search channel
        # Upload image
        # Send message

        return True
    