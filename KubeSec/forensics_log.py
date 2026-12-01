import logging
import os
from datetime import datetime

LOG_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "forensics.log")


class _TZFormatter(logging.Formatter):
    def formatTime(self, record, datefmt=None):
        return datetime.fromtimestamp(record.created).astimezone().strftime("%Y-%m-%dT%H:%M:%S%z")


_logger = logging.getLogger("kubesec.forensics")
if not _logger.handlers:
    _logger.setLevel(logging.INFO)
    _handler = logging.FileHandler(LOG_PATH, encoding="utf-8")
    _handler.setFormatter(_TZFormatter("%(asctime)s | %(message)s"))
    _logger.addHandler(_handler)
    _logger.propagate = False


def describe(value):
    try:
        return "type=%s len=%s" % (type(value).__name__, len(value))
    except Exception:
        return "type=%s" % type(value).__name__


def log_enter(component, context):
    try:
        _logger.info("%s | ENTER | %s", component, context)
    except Exception:
        pass


def log_error(component, exc):
    try:
        _logger.error("%s | ERROR | %s: %s", component, type(exc).__name__, str(exc)[:200].replace("\r", " ").replace("\n", " "))
    except Exception:
        pass
