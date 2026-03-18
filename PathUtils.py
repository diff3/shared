from pathlib import Path

from shared.ConfigLoader import ConfigLoader


def _root() -> Path:
    cfg = ConfigLoader.load_config()
    root = cfg.get("paths", {}).get("root", ".")
    return Path(root).resolve()


def _path_from_config(key: str, default: str) -> Path:
    cfg = ConfigLoader.load_config()
    raw = cfg.get("paths", {}).get(key, default)
    return (_root() / raw).resolve()


def get_def_root() -> Path:
    return _path_from_config("def_dir", "data/def")


def get_data_root() -> Path:
    return get_def_root().parent


def get_json_root() -> Path:
    cfg = ConfigLoader.load_config()
    raw = cfg.get("paths", {}).get("json_dir")
    if raw:
        return (_root() / raw).resolve()
    return get_data_root() / "json"


def get_debug_root() -> Path:
    cfg = ConfigLoader.load_config()
    raw = cfg.get("paths", {}).get("debug_dir")
    if raw:
        return (_root() / raw).resolve()
    return get_data_root() / "debug"


def get_captures_root(*, focus: bool = False) -> Path:
    root = _path_from_config("capture_dir", "data/captures")
    return root / "focus" if focus else root

def get_project_root() -> Path:
    return _root()


def get_protocol_root(*args, **kwargs) -> Path:
    return get_project_root()


def get_logs_root() -> Path:
    cfg = ConfigLoader.load_config()
    base = cfg.get("paths", {}).get("logs", "logs")
    return _root() / base


def get_server_data_root() -> Path:
    return get_data_root()
