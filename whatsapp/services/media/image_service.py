import shutil
from pathlib import Path

from django.conf import settings

from whatsapp.utils.logger import logger


class ImageService:

    def __init__(self):

        self.media_root = Path(settings.MEDIA_ROOT)

        self.pending_dir = self.media_root / "pending"

        self.published_dir = self.media_root / "published"

        self.failed_dir = self.media_root / "failed"

        self.pending_dir.mkdir(parents=True, exist_ok=True)

        self.published_dir.mkdir(parents=True, exist_ok=True)

        self.failed_dir.mkdir(parents=True, exist_ok=True)

    def move_to_published(self, post):

        source = Path(post.image.path)

        destination = self.published_dir / source.name

        shutil.move(str(source), str(destination))

        post.image.name = f"published/{source.name}"

        post.save(update_fields=["image"])

        logger.info(
            f"Moved image to published : {destination}"
        )

        return destination

    def move_to_failed(self, post):

        source = Path(post.image.path)

        destination = self.failed_dir / source.name

        shutil.move(str(source), str(destination))

        post.image.name = f"failed/{source.name}"

        post.save(update_fields=["image"])

        logger.info(
            f"Moved image to failed : {destination}"
        )

        return destination

    def image_exists(self, image_path):

        return Path(image_path).exists()
