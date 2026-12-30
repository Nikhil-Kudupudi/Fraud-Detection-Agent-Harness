"""logger.py - the shared logger.

Purpose:
    Configure logging once. A `QueueHandler` puts each record on a queue and
    a `QueueListener` thread writes it out. `basicConfig` also adds a direct
    handler to the same root logger, so every record is written twice.

Contents:
    logger - the root logger, at INFO level.

Used by:
    src/agent.py
"""

import logging
import queue
from logging.handlers import QueueHandler, QueueListener

queue = queue.Queue(-1)
handler = QueueHandler(queue)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)
logger = logging.getLogger()
logger.addHandler(handler)
thread = QueueListener(queue, logging.StreamHandler())
logging.StreamHandler()
thread.start()
