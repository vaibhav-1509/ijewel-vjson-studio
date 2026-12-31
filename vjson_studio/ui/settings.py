"""Where the app keeps its preferences.

Normally the Windows registry (QSettings native format). Setting the environment
variable ``VJSON_STUDIO_SETTINGS`` to a file path uses that ini file instead - the
test suite does this so it never touches a real user's preferences.
"""
from __future__ import annotations

import os

from PySide6.QtCore import QSettings

ORG = APP = "vjson-studio-3d"


def settings() -> QSettings:
    path = os.environ.get("VJSON_STUDIO_SETTINGS")
    if path:
        return QSettings(path, QSettings.IniFormat)
    return QSettings(ORG, APP)
