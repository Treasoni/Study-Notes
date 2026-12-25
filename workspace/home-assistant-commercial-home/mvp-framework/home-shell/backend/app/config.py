"""读取外壳配置：房间、实体白名单、动作白名单。"""

import json
import os
from pathlib import Path

DEFAULT_CONFIG = {"rooms": [], "entities": [], "actions": []}


def config_path() -> Path:
    return Path(os.environ.get("SHELL_CONFIG", "/data/config.json"))


def load_config() -> dict:
    path = config_path()
    if not path.exists():
        return DEFAULT_CONFIG
    with path.open(encoding="utf-8") as f:
        return json.load(f)
