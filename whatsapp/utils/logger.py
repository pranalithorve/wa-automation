import logging
from datetime import datetime
from pathlib import Path

from django.conf import settings


LOG_DIR = Path(settings.BASE_DIR) / "logs"

LOG_DIR.mkdir(exist_ok=True)


log_file = LOG_DIR / f"{datetime.now().strftime('%Y-%m-%d')}.log"


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file, encoding="utf-8"),
        logging.StreamHandler(),
    ],
)


logger = logging.getLogger("wa_automation")
