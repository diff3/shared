#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import yaml
from copy import deepcopy
from pathlib import Path

_config = None
_DEFAULT_CONFIG_PATH = Path("config/default.yaml")


def _merge_dicts(base: dict, override: dict) -> dict:
    """Recursive merge where override wins."""
    result = deepcopy(base)
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(result.get(k), dict):
            result[k] = _merge_dicts(result[k], v)
        else:
            result[k] = deepcopy(v)
    return result


def _apply_proxy_profile(cfg: dict) -> dict:
    """Apply proxy_profile override if defined."""
    profile_name = cfg.get("proxy_profile")
    profiles = cfg.get("proxy_profiles")

    if not profile_name or not isinstance(profiles, dict):
        return cfg

    profile_cfg = profiles.get(profile_name)
    if not isinstance(profile_cfg, dict):
        return cfg

    return _merge_dicts(cfg, profile_cfg)


class ConfigLoader:
    @staticmethod
    def get_config() -> dict:
        global _config
        if _config is None:
            _config = ConfigLoader.load_config()
        return _config

    @staticmethod
    def load_config(filepath: str = "config/config.yaml") -> dict:
        global _config

        if _config is None:
            defaults_cfg = {}
            if _DEFAULT_CONFIG_PATH.is_file():
                try:
                    with _DEFAULT_CONFIG_PATH.open("r", encoding="utf-8") as f:
                        defaults_cfg = yaml.safe_load(f) or {}
                except yaml.YAMLError as e:
                    raise RuntimeError(f"Default YAML error: {e}")

            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    cfg = yaml.safe_load(f) or {}
            except FileNotFoundError:
                raise RuntimeError(f"Config not found: {filepath}")
            except yaml.YAMLError as e:
                raise RuntimeError(f"YAML error: {e}")

            cfg = _merge_dicts(defaults_cfg, cfg)
            cfg = _apply_proxy_profile(cfg)

            _config = cfg

        return _config

    @staticmethod
    def reload_config(filepath: str = "config/config.yaml") -> dict:
        global _config
        _config = None
        return ConfigLoader.load_config(filepath)
